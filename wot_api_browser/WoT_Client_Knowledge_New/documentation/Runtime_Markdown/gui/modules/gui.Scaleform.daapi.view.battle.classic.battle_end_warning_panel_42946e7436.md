# gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel
- **Objects:** 65
- **Updated:** 2026-12-02 11:00:41

## Objects

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/classic/battle_end_warning_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BattleEndWarningPanel", 
    "BattleEndWarningPanelMeta", 
    "IAbstractPeriodView", 
    "IBattleSessionProvider", 
    "ONE_MINUTE", 
    "WWISE", 
    "_CALLBACK_NAME", 
    "_SWF_FILE_NAME", 
    "_WARNING_TEXT_KEY", 
    "_WWISE_EVENTS", 
    "_ms", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattleEndWarningPanel__isAlertTimerInterval", 
    "_BattleEndWarningPanel__validateWarningTime", 
    "_callWWISE", 
    "_dispose", 
    "isLoaded", 
    "sessionProvider", 
    "setPeriod", 
    "setTotalTime"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleEndWarningPanelMeta.BattleEndWarningPanelMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._BattleEndWarningPanel__isAlertTimerInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._BattleEndWarningPanel__validateWarningTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._callWWISE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wwiseEventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setStateS", 
    "as_setTextInfoS", 
    "as_setTotalTimeS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta.as_setStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta.as_setTextInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta.as_setTotalTimeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minutes, seconds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.hideTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel._CALLBACK_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle.onLoadEndWarningPanel

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel._SWF_FILE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BattleEndWarningPanel.swf

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel._WARNING_TEXT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

#ingame_gui:battleEndWarning/text

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel._WWISE_EVENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "APPEAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta.as_setTotalTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta.as_setStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanelMeta.as_setTextInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleEndWarningPanelMeta.BattleEndWarningPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._BattleEndWarningPanel__validateWarningTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._BattleEndWarningPanel__isAlertTimerInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._callWWISE (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel.isLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel.BattleEndWarningPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.battle_end_warning_panel._WWISE_EVENTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)