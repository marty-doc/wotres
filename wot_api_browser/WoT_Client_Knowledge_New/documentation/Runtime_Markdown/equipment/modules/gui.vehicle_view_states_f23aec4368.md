# gui.vehicle_view_states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.vehicle_view_states
- **Objects:** 68
- **Updated:** 2026-12-02 11:17:47

## Objects

### gui.vehicle_view_states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/vehicle_view_states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IVehicleViewState", 
    "NoPresentViewState", 
    "PremiumIGRViewState", 
    "SelectedViewState", 
    "WoTPlusVehicleViewState", 
    "absolute_import", 
    "collectVehicleViewStates", 
    "createState4CurrentVehicle", 
    "findFirst", 
    "prbDispatcherProperty", 
    "registerVehicleViewState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.IVehicleViewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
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
    "isRoleShown", 
    "isSuitableVehicle", 
    "isUIShown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.IVehicleViewState.getCustomizationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isCrewOpsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isCustomizationVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isEasyTankEquipEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isEasyTankEquipVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isEliteShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isLevelShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isMaintenanceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isMaintenanceVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isOnlyForEventBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Events and Handlers

### gui.vehicle_view_states.IVehicleViewState.isOptionalDevicesOpsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface

### gui.vehicle_view_states.IVehicleViewState.isRoleShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.IVehicleViewState.isUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.IVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.NoPresentViewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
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
    "isRoleShown", 
    "isSuitableVehicle", 
    "isUIShown"
  ], 
  "bases": [
    "gui.vehicle_view_states.IVehicleViewState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.NoPresentViewState.getCustomizationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isCrewOpsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isCustomizationVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isEasyTankEquipEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isEasyTankEquipVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isEliteShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isLevelShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isMaintenanceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isMaintenanceVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isOnlyForEventBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Events and Handlers

### gui.vehicle_view_states.NoPresentViewState.isOptionalDevicesOpsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface

### gui.vehicle_view_states.NoPresentViewState.isRoleShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.NoPresentViewState.isUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.NoPresentViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.PremiumIGRViewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_isDisabledInPremIGR", 
    "_resolveVehicleState", 
    "isCustomizationEnabled", 
    "isMaintenanceEnabled", 
    "isSuitableVehicle"
  ], 
  "bases": [
    "gui.vehicle_view_states.SelectedViewState"
  ]
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.vehicle_view_states.PremiumIGRViewState._resolveVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.PremiumIGRViewState"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.vehicle_view_states.PremiumIGRViewState.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.PremiumIGRViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Store and Purchases

### gui.vehicle_view_states.PremiumIGRViewState.isMaintenanceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.PremiumIGRViewState"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.vehicle_view_states.PremiumIGRViewState.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.PremiumIGRViewState"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.vehicle_view_states.SelectedViewState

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

### gui.vehicle_view_states.SelectedViewState._resolvePrbState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState._resolveVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState.getCustomizationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### gui.vehicle_view_states.SelectedViewState.isCrewOpsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### gui.vehicle_view_states.SelectedViewState.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### gui.vehicle_view_states.SelectedViewState.isCustomizationVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage, Vehicles

### gui.vehicle_view_states.SelectedViewState.isEasyTankEquipEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState.isEasyTankEquipVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState.isEliteShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState.isLevelShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState.isMaintenanceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState.isMaintenanceVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState.isOnlyForEventBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Events and Handlers

### gui.vehicle_view_states.SelectedViewState.isOptionalDevicesOpsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface

### gui.vehicle_view_states.SelectedViewState.isOutfitLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState.isRoleShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState.isUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.SelectedViewState.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.vehicle_view_states.SelectedViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.WoTPlusVehicleViewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isSuitableVehicle"
  ], 
  "bases": [
    "gui.vehicle_view_states.SelectedViewState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.WoTPlusVehicleViewState.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.vehicle_view_states.WoTPlusVehicleViewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.collectVehicleViewStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.createState4CurrentVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.vehicle_view_states.registerVehicleViewState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewState)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.vehicle_view_states.PremiumIGRViewState - **INHERITS** -> gui.vehicle_view_states.SelectedViewState (Runtime class __bases__)
- gui.vehicle_view_states.PremiumIGRViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.PremiumIGRViewState.isSuitableVehicle (Runtime class dictionary)
- gui.vehicle_view_states.PremiumIGRViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.PremiumIGRViewState.isCustomizationEnabled (Runtime class dictionary)
- gui.vehicle_view_states.PremiumIGRViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.PremiumIGRViewState.isMaintenanceEnabled (Runtime class dictionary)
- gui.vehicle_view_states.PremiumIGRViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.PremiumIGRViewState._resolveVehicleState (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **INHERITS** -> gui.vehicle_view_states.IVehicleViewState (Runtime class __bases__)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState._resolvePrbState (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isCustomizationVisible (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isUIShown (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState._resolveVehicleState (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_PROPERTY** -> gui.vehicle_view_states.SelectedViewState.prbDispatcher (Runtime property descriptor)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isCustomizationEnabled (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isEliteShown (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isMaintenanceVisible (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isLevelShown (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isOptionalDevicesOpsEnabled (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isOnlyForEventBattles (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isEasyTankEquipEnabled (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isSuitableVehicle (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isLocked (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isEasyTankEquipVisible (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isMaintenanceEnabled (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isRoleShown (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.getCustomizationTooltip (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isCrewOpsEnabled (Runtime class dictionary)
- gui.vehicle_view_states.SelectedViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.SelectedViewState.isOutfitLocked (Runtime class dictionary)
- gui.vehicle_view_states.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.vehicle_view_states.NoPresentViewState - **INHERITS** -> gui.vehicle_view_states.IVehicleViewState (Runtime class __bases__)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isCustomizationVisible (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isUIShown (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isCustomizationEnabled (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isEliteShown (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isMaintenanceVisible (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isLevelShown (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isOptionalDevicesOpsEnabled (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isOnlyForEventBattles (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isEasyTankEquipEnabled (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isSuitableVehicle (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isLocked (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isEasyTankEquipVisible (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isMaintenanceEnabled (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isRoleShown (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.isCrewOpsEnabled (Runtime class dictionary)
- gui.vehicle_view_states.NoPresentViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.NoPresentViewState.getCustomizationTooltip (Runtime class dictionary)
- gui.vehicle_view_states.WoTPlusVehicleViewState - **INHERITS** -> gui.vehicle_view_states.SelectedViewState (Runtime class __bases__)
- gui.vehicle_view_states.WoTPlusVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.WoTPlusVehicleViewState.isSuitableVehicle (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isCustomizationVisible (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isUIShown (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isCustomizationEnabled (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isEliteShown (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isMaintenanceVisible (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isLevelShown (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isOptionalDevicesOpsEnabled (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isOnlyForEventBattles (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isEasyTankEquipEnabled (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isSuitableVehicle (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isLocked (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isEasyTankEquipVisible (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isMaintenanceEnabled (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isRoleShown (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.isCrewOpsEnabled (Runtime class dictionary)
- gui.vehicle_view_states.IVehicleViewState - **DECLARES_METHOD** -> gui.vehicle_view_states.IVehicleViewState.getCustomizationTooltip (Runtime class dictionary)