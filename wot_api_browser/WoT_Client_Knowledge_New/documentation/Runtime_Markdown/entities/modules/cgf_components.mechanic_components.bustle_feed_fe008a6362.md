# cgf_components.mechanic_components.bustle_feed

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.mechanic_components.bustle_feed
- **Objects:** 29
- **Updated:** 2026-12-02 10:57:54

## Objects

### cgf_components.mechanic_components.bustle_feed

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/mechanic_components/bustle_feed.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BustleFeedController", 
    "BustleFeedVariableStorageCachingSystem", 
    "CGF", 
    "IS_CLIENT", 
    "VariableStorageComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_BustleFeedController__updateVehicleGunReloadTime", 
    "_INPUT_ACTION_NAME", 
    "_INPUT_PROFILE_NAME", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "getVariableStorageGO", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onDestroy", 
    "onObserverVehicleDataUpdated", 
    "setVariableStorageGO", 
    "set_reloadStatus", 
    "set_status", 
    "startBustleReload", 
    "statesEvents", 
    "tryActivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController._BustleFeedController__updateVehicleGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### cgf_components.mechanic_components.bustle_feed.BustleFeedController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.getVariableStorageGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.onCollectShotParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.onObserverVehicleDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.setVariableStorageGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.set_reloadStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.set_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.startBustleReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.mechanic_components.bustle_feed.BustleFeedVariableStorageCachingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.mechanic_components.bustle_feed.BustleFeedVariableStorageCachingSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedVariableStorageCachingSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.mechanic_components.bustle_feed.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.VariableStorageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVarVal", 
    "modify"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.VariableStorageComponent.getVarVal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.VariableStorageComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.bustle_feed.VariableStorageComponent.modify

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.VariableStorageComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components.mechanic_components.bustle_feed.BustleFeedVariableStorageCachingSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.mechanic_components.bustle_feed.BustleFeedVariableStorageCachingSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedVariableStorageCachingSystem.update (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.onCollectAmmoStates (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.statesEvents (Runtime property descriptor)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.getVariableStorageGO (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController._BustleFeedController__updateVehicleGunReloadTime (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.tryActivate (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.set_status (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController._collectComponentParams (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.startBustleReload (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.commandsEvents (Runtime property descriptor)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.set_reloadStatus (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.onObserverVehicleDataUpdated (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.onCollectShotParams (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController._onAvatarReady (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController._onAppearanceReady (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.getMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.onDestroy (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.getComponentParams (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.setVariableStorageGO (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.BustleFeedController._onComponentAvatarUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.VariableStorageComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.mechanic_components.bustle_feed.VariableStorageComponent - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.VariableStorageComponent.modify (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.VariableStorageComponent - **DECLARES_METHOD** -> cgf_components.mechanic_components.bustle_feed.VariableStorageComponent.getVarVal (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed - **IMPORTS** -> CGF (Runtime module namespace reference)