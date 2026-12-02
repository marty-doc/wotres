# last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins
- **Objects:** 16
- **Updated:** 2026-12-02 11:21:24

## Objects

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/shared/crosshair/plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LSVehicleStatePlugin", 
    "VEHICLE_VIEW_STATE", 
    "VehicleStatePlugin", 
    "absolute_import"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.LSVehicleStatePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.LSVehicleStatePlugin._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.LSVehicleStatePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.VEHICLE_VIEW_STATE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_VehicleStatePlugin__healthPercent", 
    "_VehicleStatePlugin__isPlayerVehicle", 
    "_VehicleStatePlugin__maxHealth", 
    "_VehicleStatePlugin__onGunReloadBoost", 
    "_VehicleStatePlugin__onPostMortemSwitched", 
    "_VehicleStatePlugin__onVehicleControlling", 
    "_VehicleStatePlugin__onVehicleFeedbackReceived", 
    "_VehicleStatePlugin__playerInfo", 
    "_VehicleStatePlugin__setHealth", 
    "_VehicleStatePlugin__setPlayerInfo", 
    "_VehicleStatePlugin__updateVehicleInfo", 
    "_onVehicleStateUpdated", 
    "_setMaxHealth", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onGunReloadBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, _, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._setMaxHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VEHICLE_VIEW_STATE - **INHERITS** -> gui.battle_control.battle_constants.VEHICLE_VIEW_STATE (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VEHICLE_VIEW_STATE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.LSVehicleStatePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.LSVehicleStatePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.LSVehicleStatePlugin._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onGunReloadBoost (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._setMaxHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__updateVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setHealth (Runtime class dictionary)