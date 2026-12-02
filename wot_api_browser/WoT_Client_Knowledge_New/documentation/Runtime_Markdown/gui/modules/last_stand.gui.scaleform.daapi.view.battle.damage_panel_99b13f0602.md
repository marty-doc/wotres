# last_stand.gui.scaleform.daapi.view.battle.damage_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.damage_panel
- **Objects:** 51
- **Updated:** 2026-12-02 11:21:17

## Objects

### last_stand.gui.scaleform.daapi.view.battle.damage_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/damage_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DamagePanel", 
    "INVALIDATE_OP", 
    "LSDamagePanel", 
    "absolute_import"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel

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

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__changeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag, entityName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__getControllingVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__getStunDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onObserverVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onReplayPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onVehicleRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__setupAnimationPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__setupDevicesStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateMaxHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateStunAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stunInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateStunSources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stunID, stunInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._changeSpeedoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._getConcurrentStatusManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._setAutoRotation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._switching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateAllySupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateAoeInspire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateBerserker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, berserkerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateCrewBuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buffName, isActive, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateCrewDeactivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debuffInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDestroyed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDeviceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateHealthFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateInspire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updatePlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairTimesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairingDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateStun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stunInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateThunderStrike

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToDeviceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToFireIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToStunTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToTankmanIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.hideStatusImmediate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.showAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.updateVehicleParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.INVALIDATE_OP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.DamagePanelMeta.DamagePanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **INHERITS** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDebuff (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairPoint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateStunSources (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairingDevice (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.getTooltipData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateMaxHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__changeVehicleSetting (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateStun (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__getControllingVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._getConcurrentStatusManager (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToFireIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateThunderStrike (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onVehicleRemoved (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairTimesState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToDeviceIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._setAutoRotation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._changeSpeedoType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.showAll (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateCrewDeactivated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDeviceState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDestroyed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__setupDevicesStates (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateHealthFromServer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._switching (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__getStunDuration (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.updateVehicleParams (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToStunTimer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateBerserker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateAllySupport (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updatePlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__setupAnimationPlayers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateInspire (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.hideStatusImmediate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateCrewBuff (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateAoeInspire (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onObserverVehicleChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToTankmanIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateStunAnimations (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onReplayPaused (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.INVALIDATE_OP - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel.updateVehiclesInfo (Runtime class dictionary)