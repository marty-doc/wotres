# fun_random.gui.vehicle_view_states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.vehicle_view_states
- **Objects:** 48
- **Updated:** 2026-12-02 10:59:53

## Objects

### fun_random.gui.vehicle_view_states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/vehicle_view_states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "FunRandomVehicleViewState", 
    "FunSubModesWatcher", 
    "SelectedViewState", 
    "absolute_import", 
    "hasDesiredSubMode"
  ]
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_FunRandomVehicleViewState__resolveStateByCurrentSubMode", 
    "_resolveVehicleState", 
    "isSuitableVehicle", 
    "setCustomizationVisible", 
    "setEliteShown", 
    "setLevelShown", 
    "setMaintenanceVisible", 
    "setRoleShown"
  ], 
  "bases": [
    "gui.vehicle_view_states.SelectedViewState", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState._FunRandomVehicleViewState__resolveStateByCurrentSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState._resolveVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setCustomizationVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, customizationVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setEliteShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eliteShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setLevelShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setMaintenanceVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maintenanceVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setRoleShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Resources and Configuration, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Resources and Configuration, Vehicles

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_isBroken", 
    "_isCustomizationEnabled", 
    "_isCustomizationVisible", 
    "_isDisabledInRent", 
    "_isEasyTankEquipEnabled", 
    "_isEasyTankEquipVisible", 
    "_isEliteShown", 
    "_isInHangar", 
    "_isLevelShown", 
    "_isMaintenanceVisible", 
    "_isOnlyForEventBattles", 
    "_isOutfitLocked", 
    "_isRoleShown", 
    "_locked", 
    "_resolvePrbState", 
    "_resolveVehicleState", 
    "getCustomizationTooltip", 
    "isCrewOpsEnabled", 
    "isCustomizationEnabled", 
    "isCustomizationVisible", 
    "isEasyTankEquipEnabled", 
    "isEasyTankEquipVisible", 
    "isEliteShown", 
    "isLevelShown", 
    "isLocked", 
    "isMaintenanceEnabled", 
    "isMaintenanceVisible", 
    "isOnlyForEventBattles", 
    "isOptionalDevicesOpsEnabled", 
    "isOutfitLocked", 
    "isRoleShown", 
    "isSuitableVehicle", 
    "isUIShown", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.vehicle_view_states.IVehicleViewState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState._resolvePrbState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState._resolveVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.getCustomizationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isCrewOpsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isCustomizationVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isEasyTankEquipEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isEasyTankEquipVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isEliteShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isLevelShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isMaintenanceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isMaintenanceVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isOnlyForEventBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Events and Handlers

### fun_random.gui.vehicle_view_states.SelectedViewState.isOptionalDevicesOpsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface

### fun_random.gui.vehicle_view_states.SelectedViewState.isOutfitLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isRoleShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.isUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.SelectedViewState.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### fun_random.gui.vehicle_view_states.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

## Relationships

- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **INHERITS** -> gui.vehicle_view_states.IVehicleViewState (Runtime class __bases__)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState._resolvePrbState (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isCustomizationVisible (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isUIShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState._resolveVehicleState (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_PROPERTY** -> fun_random.gui.vehicle_view_states.SelectedViewState.prbDispatcher (Runtime property descriptor)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isCustomizationEnabled (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isEliteShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isMaintenanceVisible (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isLevelShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isOptionalDevicesOpsEnabled (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isOnlyForEventBattles (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isEasyTankEquipEnabled (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isSuitableVehicle (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isLocked (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isEasyTankEquipVisible (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isMaintenanceEnabled (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isRoleShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.getCustomizationTooltip (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isCrewOpsEnabled (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.SelectedViewState.isOutfitLocked (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState - **INHERITS** -> gui.vehicle_view_states.SelectedViewState (Runtime class __bases__)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunRandomVehicleViewState._FunRandomVehicleViewState__resolveStateByCurrentSubMode (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunRandomVehicleViewState._resolveVehicleState (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setMaintenanceVisible (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setEliteShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.isSuitableVehicle (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setCustomizationVisible (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setLevelShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState - **DECLARES_METHOD** -> fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setRoleShown (Runtime class dictionary)