# last_stand.gui.battle_control.controllers.battle_gui_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.gui.battle_control.controllers.battle_gui_controller
- **Objects:** 61
- **Updated:** 2026-12-02 11:20:26

## Objects

### last_stand.gui.battle_control.controllers.battle_gui_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_control/controllers/battle_gui_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Event", 
    "LSArenaPhasesComponent", 
    "LSBattleGUIController", 
    "LSBattleGUIControllerBase", 
    "LSBattleGoal", 
    "absolute_import", 
    "decimal_round", 
    "division", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent._onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent._setupEnvironment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Maps and Environment

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.cleanBCMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.hideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.isLastPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.onCleanBCMarkersRequested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Client-Server Communication, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Damage and Destruction, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.onHideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_activeEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Maps and Environment

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_activePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "MAX_UI_CONVOY_PROGRESS", 
    "_BATTLE_GOALS_WITHOUT_TIMER", 
    "_getHintParams", 
    "_getRelevantGoal", 
    "_removeBattleCommunicationMarkers", 
    "getEnemiesInfo", 
    "updateConvoyDistanceIndicator", 
    "updateConvoyHealth", 
    "updateConvoyStatus", 
    "updateEnemiesInfo", 
    "updateEnemiesStatus", 
    "updateHealthBreakpoints"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController._getHintParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController._getRelevantGoal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController._removeBattleCommunicationMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.getEnemiesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateConvoyDistanceIndicator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateConvoyHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateConvoyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, convoyStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateEnemiesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemiesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateEnemiesStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemiesStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateHealthBreakpoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, healthBreakpoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_BATTLE_GOALS_WITHOUT_TIMER", 
    "_TIME_TO_END_NOTIFY", 
    "_UPDATE_PERIOD", 
    "_getAliveAllyVehicles", 
    "_getHintParams", 
    "_getRelevantGoal", 
    "_isPlayerVehicle", 
    "_onHideBattleHint", 
    "_onPhaseChanged", 
    "_onPhaseTimeChanged", 
    "_removeBattleCommunicationMarkers", 
    "_showRelevantBattleHint", 
    "_update", 
    "_updateBuff", 
    "addVehicleMarkerIcon", 
    "applyBuff", 
    "arenaPhases", 
    "battleHintsCtrl", 
    "currentGoal", 
    "getControllerID", 
    "guiSessionProvider", 
    "isVehicleHidden", 
    "isVehicleInvulnerable", 
    "onFactorsReady", 
    "removeVehicleMarkerIcon", 
    "setVehicleHidden", 
    "setVehicleInvulnerable", 
    "startControl", 
    "stopControl", 
    "unApplyBuff", 
    "vehicleMarkerIcons"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._getAliveAllyVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._getHintParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._getRelevantGoal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._onHideBattleHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleHint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaPhases)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, prev, lastPhase, isTimerAlarmEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._removeBattleCommunicationMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._showRelevantBattleHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevGoal, newGoal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._updateBuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.addVehicleMarkerIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Interface and HUD, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.applyBuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.arenaPhases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.battleHintsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.currentGoal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.isVehicleHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.isVehicleInvulnerable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.onFactorsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.removeVehicleMarkerIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Interface and HUD, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.setVehicleHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isHidden)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.setVehicleInvulnerable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isInvulnerable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.unApplyBuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.vehicleMarkerIcons

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase"
}

**Additional Topics:** Battle Interface and HUD, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGoal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CONVOY_DESTROYED_ENEMIES_LEFT", 
    "DESTROY_ENEMIES", 
    "LAST_WAVE_FINISHED", 
    "STOP_CONVOY", 
    "UNKNOWN", 
    "WAVE_FINISHED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.battle_gui_controller.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController - **INHERITS** -> last_stand.gui.battle_control.controllers.battle_gui_controller_base.LSBattleGUIControllerBase (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateEnemiesInfo (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.getEnemiesInfo (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateConvoyHealth (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateHealthBreakpoints (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateConvoyDistanceIndicator (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateConvoyStatus (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController._getHintParams (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController._getRelevantGoal (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController.updateEnemiesStatus (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIController._removeBattleCommunicationMarkers (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGoal - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.onCleanBCMarkersRequested (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.onHideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.onFactorsReady (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._onPhaseChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._update (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._removeBattleCommunicationMarkers (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.unApplyBuff (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.removeVehicleMarkerIcon (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.setVehicleInvulnerable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.applyBuff (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.isVehicleHidden (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._getRelevantGoal (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.vehicleMarkerIcons (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.addVehicleMarkerIcon (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._showRelevantBattleHint (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.currentGoal (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.isVehicleInvulnerable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.getControllerID (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._updateBuff (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.arenaPhases (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._isPlayerVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._getHintParams (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._onHideBattleHint (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.startControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.battleHintsCtrl (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase._getAliveAllyVehicles (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.LSBattleGUIControllerBase.setVehicleHidden (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.battle_gui_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.battle_gui_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.battle_gui_controller.Event - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.battle_gui_controller.Event.clear (Runtime class dictionary)