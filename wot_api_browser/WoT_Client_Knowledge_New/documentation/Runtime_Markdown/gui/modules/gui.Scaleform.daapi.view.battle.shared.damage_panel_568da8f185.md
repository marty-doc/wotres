# gui.Scaleform.daapi.view.battle.shared.damage_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.damage_panel
- **Objects:** 222
- **Updated:** 2026-12-02 11:00:46

## Objects

### gui.Scaleform.daapi.view.battle.shared.damage_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "ALL_VEHICLE_GUI_ITEMS", 
    "AUTO_ROTATION_FLAG", 
    "BattleReplay", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "ConcurrentStatusManager", 
    "DamagePanel", 
    "DamagePanelMeta", 
    "GUI", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "INGAME_GUI", 
    "IPrebattleSetupsListener", 
    "ISettingsCore", 
    "InputKeyMode", 
    "LAYER_NAMES", 
    "Math", 
    "PythonTimer", 
    "STATUS_ID", 
    "StunInfo", 
    "VEHICLE_VIEW_STATE", 
    "_ActionScriptTimer", 
    "_IStatusAnimPlayer", 
    "_PythonTimer", 
    "_SIEGE_STATE", 
    "_STATE_HANDLERS", 
    "_TankIndicatorCtrl", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "formatHealthProgress", 
    "g_playerEvents", 
    "g_replayEvents", 
    "i18n", 
    "listitems", 
    "logging", 
    "math", 
    "normalizeHealthPercent", 
    "settings_constants", 
    "typing", 
    "vehicle_getter", 
    "viewvalues", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.AUTO_ROTATION_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IGNORE_IN_UI", 
    "TURN_OFF", 
    "TURN_ON"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_updateBuffAnimation", 
    "deleteStatus", 
    "destroy", 
    "setStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager._updateBuffAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager.deleteStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statusName, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_DamagePanel__CREW_BUFF_PLAYER_ID", 
    "_DamagePanel__changeVehicleSetting", 
    "_DamagePanel__getControllingVehicle", 
    "_DamagePanel__getStunDuration", 
    "_DamagePanel__onObserverVehicleChanged", 
    "_DamagePanel__onReplayPaused", 
    "_DamagePanel__onSettingsChanged", 
    "_DamagePanel__onVehicleControlling", 
    "_DamagePanel__onVehicleRemoved", 
    "_DamagePanel__setupAnimationPlayers", 
    "_DamagePanel__setupDevicesStates", 
    "_DamagePanel__updateMaxHealth", 
    "_DamagePanel__updateStunAnimations", 
    "_DamagePanel__updateStunSources", 
    "_changeSpeedoType", 
    "_dispose", 
    "_getConcurrentStatusManager", 
    "_onVehicleStateUpdated", 
    "_populate", 
    "_setAutoRotation", 
    "_switching", 
    "_updateAllySupport", 
    "_updateAoeInspire", 
    "_updateBerserker", 
    "_updateCrewBuff", 
    "_updateCrewDeactivated", 
    "_updateDebuff", 
    "_updateDestroyed", 
    "_updateDeviceState", 
    "_updateHealth", 
    "_updateHealthFromServer", 
    "_updateInspire", 
    "_updatePlayerInfo", 
    "_updateRepairPoint", 
    "_updateRepairTimesState", 
    "_updateRepairingDevice", 
    "_updateStun", 
    "_updateThunderStrike", 
    "clickToDeviceIcon", 
    "clickToFireIcon", 
    "clickToStunTimer", 
    "clickToTankmanIcon", 
    "getTooltipData", 
    "hideStatusImmediate", 
    "sessionProvider", 
    "settingsCore", 
    "showAll", 
    "updateVehicleParams", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DamagePanelMeta.DamagePanelMeta", 
    "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__changeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag, entityName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__getControllingVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__getStunDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__onObserverVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__onReplayPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__onVehicleRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__setupAnimationPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__setupDevicesStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__updateMaxHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__updateStunAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stunInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__updateStunSources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stunID, stunInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._changeSpeedoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._getConcurrentStatusManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._setAutoRotation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._switching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateAllySupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateAoeInspire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateBerserker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, berserkerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateCrewBuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buffName, isActive, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateCrewDeactivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debuffInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateDestroyed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateDeviceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateHealthFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateInspire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updatePlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateRepairPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateRepairTimesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateRepairingDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateStun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stunInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateThunderStrike

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.clickToDeviceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.clickToFireIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.clickToStunTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.clickToTankmanIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.hideStatusImmediate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.showAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.updateVehicleParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "as_hideStatusS", 
    "as_resetS", 
    "as_setAutoRotationS", 
    "as_setCrewDeactivatedS", 
    "as_setCruiseModeS", 
    "as_setFireInVehicleS", 
    "as_setPlaybackSpeedS", 
    "as_setPlayerInfoS", 
    "as_setRepairTimesVisibleS", 
    "as_setSpeedModeS", 
    "as_setStaticDataS", 
    "as_setStatusTimerSnapshotS", 
    "as_setVehicleDestroyedS", 
    "as_setupS", 
    "as_setupWheeledS", 
    "as_showS", 
    "as_showStatusS", 
    "as_updateDeviceStateS", 
    "as_updateHealthS", 
    "as_updateRepairingDeviceS", 
    "as_updateSpeedS", 
    "clickToDeviceIcon", 
    "clickToFireIcon", 
    "clickToStunTimer", 
    "clickToTankmanIcon", 
    "getTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_hideStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statusID, animated)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_resetS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setAutoRotationS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setCrewDeactivatedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setCruiseModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setFireInVehicleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInFire)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setPlaybackSpeedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setPlayerInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerName, clanName, regionName, vehicleTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setRepairTimesVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setSpeedModeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setStaticDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fireMsg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setStatusTimerSnapshotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statusID, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setVehicleDestroyedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setupS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, healthStr, progress, indicatorType, crewLayout, yawLimits, hasTurretRotator, hasWheel, isAutoRotationOn, hasYoh, isAlive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setupWheeledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wheelsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_showS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_showStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statusID, time, animated)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_updateDeviceStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, deviceState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_updateHealthS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, healthStr, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_updateRepairingDeviceS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, percents, seconds, repairMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_updateSpeedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.clickToDeviceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.clickToFireIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.clickToStunTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.clickToTankmanIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController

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

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1095, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_NOCLAN", 
    "DYNAMICSQUAD_ALLY_DISABLED", 
    "DYNAMICSQUAD_ALLY_RECEIVED", 
    "DYNAMICSQUAD_ALLY_WASSENT", 
    "DYNAMICSQUAD_ENEMY_ADD", 
    "DYNAMICSQUAD_ENEMY_DISABLED", 
    "DYNAMICSQUAD_ENEMY_RECEIVED", 
    "DYNAMICSQUAD_ENEMY_WASSENT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYLEFT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYRIGHT", 
    "DYNAMICSQUAD_INVITE", 
    "EFFICIENCYRIBBONS_AIRSTRIKEDMG", 
    "EFFICIENCYRIBBONS_ARMOR", 
    "EFFICIENCYRIBBONS_ARTILLERYDMG", 
    "EFFICIENCYRIBBONS_ASSISTBYABILITY", 
    "EFFICIENCYRIBBONS_ASSISTSPOT", 
    "EFFICIENCYRIBBONS_ASSISTSTUN", 
    "EFFICIENCYRIBBONS_ASSISTTRACK", 
    "EFFICIENCYRIBBONS_BERSERKER", 
    "EFFICIENCYRIBBONS_BONUSRIBBON", 
    "EFFICIENCYRIBBONS_BURN", 
    "EFFICIENCYRIBBONS_CANNONDMG", 
    "EFFICIENCYRIBBONS_CAPTURE", 
    "EFFICIENCYRIBBONS_CRITS", 
    "EFFICIENCYRIBBONS_DAMAGE", 
    "EFFICIENCYRIBBONS_DAMAGEBYBATTLESHIP", 
    "EFFICIENCYRIBBONS_DAMAGEBYDESTROYER", 
    "EFFICIENCYRIBBONS_DAMAGEBYMINEFIELD", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_DEATHZONE", 
    "EFFICIENCYRIBBONS_DEFENCE", 
    "EFFICIENCYRIBBONS_DEFENDERBONUS", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDAMAGED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDESTROYED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLESDEFENDED", 
    "EFFICIENCYRIBBONS_ENEMYSECTORCAPTURED", 
    "EFFICIENCYRIBBONS_ENUM", 
    "EFFICIENCYRIBBONS_FIREDAMAGEZONE", 
    "EFFICIENCYRIBBONS_HEALTHADDED", 
    "EFFICIENCYRIBBONS_HEROCKET", 
    "EFFICIENCYRIBBONS_KILL", 
    "EFFICIENCYRIBBONS_MINEFIELDZONE", 
    "EFFICIENCYRIBBONS_RAM", 
    "EFFICIENCYRIBBONS_RECEIVEDBURN", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_RECEIVEDBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYMINEFIELD", 
    "EFFICIENCYRIBBONS_RECEIVEDBYSMOKE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_RECEIVEDCRITS", 
    "EFFICIENCYRIBBONS_RECEIVEDDAMAGE", 
    "EFFICIENCYRIBBONS_RECEIVEDDMGBYSPAWNEDBOT", 
    "EFFICIENCYRIBBONS_RECEIVEDHEROCKET", 
    "EFFICIENCYRIBBONS_RECEIVEDRAM", 
    "EFFICIENCYRIBBONS_RECEIVEDWORLDCOLLISION", 
    "EFFICIENCYRIBBONS_SPAWNEDBOTDMG", 
    "EFFICIENCYRIBBONS_SPOTTED", 
    "EFFICIENCYRIBBONS_STATICDEATHZONE", 
    "EFFICIENCYRIBBONS_STUN", 
    "EFFICIENCYRIBBONS_VEHICLERECOVERY", 
    "EFFICIENCYRIBBONS_WORLDCOLLISION", 
    "EFFICIENCYRIBBONS_ZONEBLIZZARD", 
    "EFFICIENCYRIBBONS_ZONEFIRE", 
    "EFFICIENCYRIBBONS_ZONEFOG", 
    "EFFICIENCYRIBBONS_ZONERAIN", 
    "EFFICIENCYRIBBONS_ZONESANDSTORM", 
    "EFFICIENCYRIBBONS_ZONESMOKE", 
    "EFFICIENCYRIBBONS_ZONETORNADO", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_NOTE", 
    "FLAGNOTIFICATION_FLAGABSORBED", 
    "FLAGNOTIFICATION_FLAGCAPTURED", 
    "FLAGNOTIFICATION_FLAGDELIVERED", 
    "FLAGNOTIFICATION_FLAGINBASE", 
    "FLAGS_TIMER", 
    "FORTCONSUMABLES_TIMER_POSTFIX", 
    "GRILLE_STATUS_RELOAD", 
    "GRILLE_STATUS_SPEEDLIMIT", 
    "HELPSCREEN_HINT_DESCRIPTION", 
    "HELPSCREEN_HINT_PRESS", 
    "HELPSCREEN_MAPBOX_DESCRIPTION", 
    "HELPSCREEN_MAPBOX_PRESS", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_ENTER", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITPILLBOX", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITSIEGE", 
    "HELPSCREEN_PILLBOX_NOBINDING", 
    "HELPSCREEN_PILLBOX_PRESS", 
    "HINT_NOBINDINGKEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.chat_example

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.chat_shortcuts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.efficiencyribbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.getRewardWindowBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.getRewardWindowDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.getRewardWindowHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.getRewardWindowSubHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.siegeModeHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "hideSetupsView", 
    "onArenaLoaded", 
    "showSetupsView", 
    "stopSetupsSelection", 
    "updateVehicleParams", 
    "updateVehicleSetups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener.hideSetupsView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener.onArenaLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener.showSetupsView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener.stopSetupsSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener.updateVehicleParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, factors)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener.updateVehicleSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.InputKeyMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "IGNORE_RESULT", 
    "NO_HANDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.LAYER_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CURSOR", 
    "DIALOGS", 
    "FOCUS_ORDER", 
    "FULLSCREEN_WINDOWS", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "LAYER_ORDER", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUBVIEW", 
    "SYSTEM_MESSAGES", 
    "TOOL_TIPS", 
    "TOP_SUB_VIEW", 
    "UNDEFINED", 
    "VIEWS", 
    "WAITING", 
    "WINDOWS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_setViewSnapshot", 
    "_startTick", 
    "_stopTick", 
    "_tick", 
    "_timeInterval", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer._tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.STATUS_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BUFF", 
    "STUN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

StunInfo(startTime, endTime, duration, totalTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "duration", 
    "endTime", 
    "startTime", 
    "totalTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new StunInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new StunInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo.duration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo.startTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo.totalTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._ActionScriptTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "hideStatus", 
    "showStatus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._ActionScriptTimer.hideStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, animated)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._ActionScriptTimer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._ActionScriptTimer.showStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._ActionScriptTimer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "hasStatus", 
    "hideStatus", 
    "showStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer.hasStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer.hideStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, animated)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer.showStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_hideView", 
    "_setViewSnapshot", 
    "_showView", 
    "hideStatus", 
    "showStatus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer", 
    "gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer._hideView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer._showView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBubble)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer.hideStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, animated)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer.showStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "setup", 
    "vehicleRemoved"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, yawLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl.vehicleRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.formatHealthProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (health, maxHealth)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.g_playerEvents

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

### gui.Scaleform.daapi.view.battle.shared.damage_panel.g_replayEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.normalizeHealthPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (health, maxHealth)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.damage_panel.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> gui.battle_control.vehicle_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.DamagePanelMeta.DamagePanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **INHERITS** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateDebuff (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateRepairPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__updateStunSources (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateRepairingDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__updateMaxHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__changeVehicleSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateStun (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__getControllingVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._getConcurrentStatusManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.clickToFireIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateThunderStrike (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__onVehicleRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateRepairTimesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.clickToDeviceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._setAutoRotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._changeSpeedoType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.showAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateCrewDeactivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateDeviceState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__setupDevicesStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateHealthFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._switching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__getStunDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.updateVehicleParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.clickToStunTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateBerserker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateAllySupport (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updatePlayerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__setupAnimationPlayers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateInspire (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.hideStatusImmediate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateCrewBuff (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._updateAoeInspire (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__onObserverVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel.clickToTankmanIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__updateStunAnimations (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel._DamagePanel__onReplayPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl.setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._TankIndicatorCtrl.vehicleRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.AUTO_ROTATION_FLAG - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.PythonTimer._tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo.totalTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo.startTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo.duration (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.StunInfo.endTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener.updateVehicleParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener.updateVehicleSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener.showSetupsView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener.hideSetupsView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener.onArenaLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.IPrebattleSetupsListener.stopSetupsSelection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._ActionScriptTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._ActionScriptTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._ActionScriptTimer.showStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._ActionScriptTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._ActionScriptTimer.hideStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer.showStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._PythonTimer.hideStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.LAYER_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.STATUS_ID - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager.deleteStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager._updateBuffAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.ConcurrentStatusManager.setStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setRepairTimesVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.clickToDeviceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.clickToStunTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_updateRepairingDeviceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_updateHealthS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_resetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_hideStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setStaticDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setupS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setAutoRotationS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setupWheeledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setCrewDeactivatedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setSpeedModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.clickToFireIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setFireInVehicleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_updateSpeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_updateDeviceStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setStatusTimerSnapshotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setPlayerInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_showStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setPlaybackSpeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.clickToTankmanIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setVehicleDestroyedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanelMeta.as_setCruiseModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer.showStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer.hasStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._IStatusAnimPlayer.hideStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.InputKeyMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE.getMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.damage_panel._SIEGE_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_panel - **IMPORTS** -> BigWorld (Runtime module namespace reference)