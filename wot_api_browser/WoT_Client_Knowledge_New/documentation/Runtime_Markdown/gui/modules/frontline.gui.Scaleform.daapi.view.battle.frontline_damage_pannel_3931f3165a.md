# frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel
- **Objects:** 54
- **Updated:** 2026-12-02 10:59:02

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_damage_pannel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "DamagePanel", 
    "FrontlineDamagePanel", 
    "FrontlineDamagePanelMeta", 
    "absolute_import"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__changeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag, entityName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__getControllingVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__getStunDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onObserverVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onReplayPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onVehicleRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__setupAnimationPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__setupDevicesStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateMaxHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateStunAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stunInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateStunSources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stunID, stunInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._changeSpeedoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._getConcurrentStatusManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._setAutoRotation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._switching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateAllySupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateAoeInspire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateBerserker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, berserkerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateCrewBuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buffName, isActive, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateCrewDeactivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debuffInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDestroyed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDeviceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateHealthFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateInspire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updatePlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairTimesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairingDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateStun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stunInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateThunderStrike

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToDeviceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToFireIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToStunTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToTankmanIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.hideStatusImmediate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.showAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.updateVehicleParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_FrontlineDamagePanel__setGeneralBonus", 
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel", 
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.FrontlineDamagePanelMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._FrontlineDamagePanel__setGeneralBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setGeneralBonusS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta.as_setGeneralBonusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta"
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.DamagePanelMeta.DamagePanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **INHERITS** -> gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDebuff (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairPoint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateStunSources (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairingDevice (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.getTooltipData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateMaxHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__changeVehicleSetting (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateStun (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__getControllingVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._getConcurrentStatusManager (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToFireIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateThunderStrike (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onVehicleRemoved (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairTimesState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToDeviceIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._setAutoRotation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._onVehicleStateUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._changeSpeedoType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.showAll (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateCrewDeactivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDeviceState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onVehicleControlling (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDestroyed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__setupDevicesStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateHealthFromServer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._switching (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__getStunDuration (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.updateVehicleParams (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToStunTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateBerserker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateAllySupport (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updatePlayerInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__setupAnimationPlayers (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateInspire (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.hideStatusImmediate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateCrewBuff (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateAoeInspire (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.updateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onObserverVehicleChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToTankmanIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateStunAnimations (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onReplayPaused (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel - **INHERITS** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.FrontlineDamagePanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._FrontlineDamagePanel__setGeneralBonus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta.as_setGeneralBonusS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel - **IMPORTS** -> BigWorld (Runtime module namespace reference)