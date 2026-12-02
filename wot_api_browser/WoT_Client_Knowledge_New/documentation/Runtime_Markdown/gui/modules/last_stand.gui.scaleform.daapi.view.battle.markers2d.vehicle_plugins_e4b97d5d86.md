# last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins
- **Objects:** 43
- **Updated:** 2026-12-02 11:21:19

## Objects

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "FEEDBACK_EVENT_ID", 
    "LSTeamInfoStatsComponent", 
    "LSVehicleMarkerPlugin", 
    "LS_OBELISK_ACTIVE_TIME", 
    "LS_OBELISK_VEH_MARKER", 
    "LS_ROLE_PREFIX", 
    "MARKER_HIT_EVENTS", 
    "PLAYERS_TEAM", 
    "R", 
    "RespawnableVehicleMarkerPlugin", 
    "VEHICLE_MARKER", 
    "absolute_import", 
    "backport", 
    "getVehicleRole"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.FEEDBACK_EVENT_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.FEEDBACK_EVENT_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_getValue", 
    "getAssist", 
    "getBlocked", 
    "getDamage", 
    "getInstance", 
    "getTeamHealth", 
    "getTeamSouls", 
    "onDestroy", 
    "set_assist", 
    "set_blocked", 
    "set_damage", 
    "set_teamHealth"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getAssist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getTeamSouls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_assist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_blocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_damage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_teamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ICON_HIT_BLOCKED", 
    "IGNORE_FEEDBACKS", 
    "_LSVehicleMarkerPlugin__onVehicleBuffIconAdded", 
    "_LSVehicleMarkerPlugin__onVehicleInvulnerabilityChanged", 
    "_getActiveCommandTime", 
    "_getMarkerSymbol", 
    "_getVehicleClassTag", 
    "_getVehicleName", 
    "_hideVehicleMarker", 
    "_onClearObeliskMarker", 
    "_onVehicleFeedbackReceived", 
    "_restoreMarker", 
    "_setMarkerInitialState", 
    "fini", 
    "init", 
    "invalidateVehicleStatus", 
    "lsBattleGuiCtrl", 
    "vehicleStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleBuffIconAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleInvulnerabilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isInvulnerable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getActiveCommandTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getMarkerSymbol

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getVehicleClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nameParts, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._hideVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._onClearObeliskMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._restoreMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._setMarkerInitialState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.vehicleStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LS_OBELISK_ACTIVE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LS_OBELISK_VEH_MARKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsObelisk

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LS_ROLE_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ls_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.PLAYERS_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.R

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

**Additional Topics:** XML and Game Configuration

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_restoreMarker", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin._restoreMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.VEHICLE_MARKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LSVehicleMarkerUI

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.getVehicleRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getAssist (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getTeamHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_teamHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_blocked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_damage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getBlocked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent._getValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getDamage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_assist (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getTeamSouls (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.FEEDBACK_EVENT_ID - **INHERITS** -> gui.battle_control.battle_constants.FEEDBACK_EVENT_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.FEEDBACK_EVENT_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.vehicleStats (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getMarkerSymbol (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getVehicleClassTag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleBuffIconAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleInvulnerabilityChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getVehicleName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._setMarkerInitialState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getActiveCommandTime (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._hideVehicleMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._onClearObeliskMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins - **IMPORTS** -> BigWorld (Runtime module namespace reference)