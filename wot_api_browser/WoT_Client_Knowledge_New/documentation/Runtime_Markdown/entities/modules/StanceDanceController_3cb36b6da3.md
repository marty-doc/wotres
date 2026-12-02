# StanceDanceController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/StanceDanceController
- **Objects:** 86
- **Updated:** 2026-12-02 10:57:05

## Objects

### StanceDanceController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/StanceDanceController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "STANCE_DANCE_STATE", 
    "StanceDanceController", 
    "StanceDanceParams", 
    "StanceDanceState", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_LOG_STANCE_DANCE_DEBUG", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "math_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.IMechanicCommandsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "commandsEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### StanceDanceController.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.IMechanicCommandsComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### StanceDanceController.IMechanicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### StanceDanceController.IMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.IMechanicState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.IMechanicStatesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMechanicState", 
    "statesEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### StanceDanceController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### StanceDanceController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### StanceDanceController.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.STANCE_DANCE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE_ABILITY_FIGHT", 
    "ACTIVE_ABILITY_MASK", 
    "ACTIVE_ABILITY_TURBO", 
    "ENERGY_GAIN_MASK", 
    "ENERGY_SPD_BOOSTED", 
    "ENERGY_TIMER_ON", 
    "ENGINE_DEAD", 
    "FACTOR_BONUS_MASK", 
    "STANCE_FIGHT", 
    "STANCE_MASK", 
    "STANCE_TURBO", 
    "SWITCHING_STANCE", 
    "TURBO_PASSIVE_BONUSES_MASK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getMechanicState", 
    "onDestroy", 
    "set_abilityState", 
    "statesEvents", 
    "trySwitchStance", 
    "tryUseActiveAbility", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### StanceDanceController.StanceDanceController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### StanceDanceController.StanceDanceController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### StanceDanceController.StanceDanceController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StanceDanceController.StanceDanceController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceController"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### StanceDanceController.StanceDanceController.set_abilityState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceController"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StanceDanceController.StanceDanceController.trySwitchStance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceController"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceController.tryUseActiveAbility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceController"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StanceDanceController.StanceDanceParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "activeFightAccuracyBonus", 
    "activeFightAfterShotDispersionBonus", 
    "activeFightAimSpeedBonus", 
    "activeFightCost", 
    "activeFightDuration", 
    "activeFightReloadSpdBonus", 
    "activeFightStabilizeBonus", 
    "activeTurboBkwdSpdBonusKmh", 
    "activeTurboCost", 
    "activeTurboDuration", 
    "activeTurboEnginePowerBonus", 
    "activeTurboFwdSpdBonusKmh", 
    "activeTurboRammingDmgBonus", 
    "activeTurboRotationSpeedDebuff", 
    "gainEnergyTime", 
    "gainFightEnergyPoints", 
    "gainTurboEnergyBonusPoints", 
    "gainTurboEnergyPoints", 
    "gainTurboEnergySpdLimitKmh", 
    "getDefaultMechanicsMiscAttributes", 
    "impulse", 
    "maxEnergy", 
    "passiveFightEnergyBonusPerHit", 
    "passiveTurboAccuracyDebuff", 
    "passiveTurboAfterShotDispersionDebuff", 
    "passiveTurboAimSpeedDebuff", 
    "passiveTurboBkwdSpdBonusKmh", 
    "passiveTurboEnginePowerBonus", 
    "passiveTurboFwdSpdBonusKmh", 
    "passiveTurboStabilizeDebuff", 
    "timeSwitchStance"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceParams"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceParams"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceParams"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### StanceDanceController.StanceDanceState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "fromComponentStatus", 
    "getFightEnergyRatio", 
    "getTurboEnergyRatio", 
    "isActiveFightState", 
    "isActiveTurboState", 
    "isEngineDeadState", 
    "isEnoughEnergyToActivate", 
    "isFightState", 
    "isGainingEnergy", 
    "isGainingEnergyBoosted", 
    "isSwitchingState", 
    "isTransition", 
    "isTurboState", 
    "progressFight", 
    "progressTurbo", 
    "timeLeftActiveFight", 
    "timeLeftActiveTurbo", 
    "transitionTimeLeft"
  ], 
  "bases": [
    "StanceDanceController.StanceDanceState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### StanceDanceController.StanceDanceState.getFightEnergyRatio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.getTurboEnergyRatio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.isActiveFightState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.isActiveTurboState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.isEngineDeadState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.isEnoughEnergyToActivate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.isFightState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.isGainingEnergy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.isGainingEnergyBoosted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.isSwitchingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.isTurboState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.progressFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.progressTurbo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.timeLeftActiveFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.timeLeftActiveTurbo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.StanceDanceState.transitionTimeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.StanceDanceState"
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.VehicleDynamicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### StanceDanceController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

### StanceDanceController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StanceDanceController.VehicleMechanicCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVATE", 
    "ALTERNATIVE_ACTIVATE", 
    "CANCELLED", 
    "DEACTIVATE", 
    "MANUAL_RELOAD", 
    "PREPARING", 
    "SWITCH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StanceDanceController.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "StanceDanceController.VehicleMechanicCommand"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StanceDanceController.VehicleMechanicKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StanceDanceController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StanceDanceController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StanceDanceController.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StanceDanceController._LOG_STANCE_DANCE_DEBUG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### StanceDanceController.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StanceDanceController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### StanceDanceController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StanceDanceController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables

## Relationships

- StanceDanceController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StanceDanceController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StanceDanceController.ReprInjector - **DECLARES_METHOD** -> StanceDanceController.ReprInjector.simple (Runtime class dictionary)
- StanceDanceController.ReprInjector - **DECLARES_METHOD** -> StanceDanceController.ReprInjector.withParent (Runtime class dictionary)
- StanceDanceController.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- StanceDanceController.VehicleMechanicCommand - **DECLARES_METHOD** -> StanceDanceController.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- StanceDanceController.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StanceDanceController.IMechanicState - **DECLARES_METHOD** -> StanceDanceController.IMechanicState.isTransition (Runtime class dictionary)
- StanceDanceController.StanceDanceParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- StanceDanceController.StanceDanceParams - **DECLARES_METHOD** -> StanceDanceController.StanceDanceParams._applyMechanicsAttrs (Runtime class dictionary)
- StanceDanceController.StanceDanceParams - **DECLARES_METHOD** -> StanceDanceController.StanceDanceParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- StanceDanceController.StanceDanceParams - **DECLARES_METHOD** -> StanceDanceController.StanceDanceParams._readMechanicsParams (Runtime class dictionary)
- StanceDanceController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- StanceDanceController.VehicleMechanicKey - **DECLARES_PROPERTY** -> StanceDanceController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- StanceDanceController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- StanceDanceController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- StanceDanceController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StanceDanceController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- StanceDanceController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- StanceDanceController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- StanceDanceController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> StanceDanceController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- StanceDanceController.VehicleDynamicComponent - **DECLARES_METHOD** -> StanceDanceController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- StanceDanceController.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StanceDanceController.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> StanceDanceController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- StanceDanceController - **IMPORTS** -> math_utils (Runtime module namespace reference)
- StanceDanceController.StanceDanceState - **INHERITS** -> StanceDanceController.StanceDanceState (Runtime class __bases__)
- StanceDanceController.StanceDanceState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.timeLeftActiveFight (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.progressFight (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.getTurboEnergyRatio (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_METHOD** -> StanceDanceController.StanceDanceState.fromComponentStatus (Runtime class dictionary)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.timeLeftActiveTurbo (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.isSwitchingState (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_METHOD** -> StanceDanceController.StanceDanceState.isTransition (Runtime class dictionary)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.progressTurbo (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.isGainingEnergyBoosted (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.isEnoughEnergyToActivate (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.isTurboState (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.isGainingEnergy (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.isActiveTurboState (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.isFightState (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.isEngineDeadState (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.getFightEnergyRatio (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.isActiveFightState (Runtime property descriptor)
- StanceDanceController.StanceDanceState - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceState.transitionTimeLeft (Runtime property descriptor)
- StanceDanceController - **IMPORTS** -> typing (Runtime module namespace reference)
- StanceDanceController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StanceDanceController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> StanceDanceController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- StanceDanceController.IMechanicStatesComponent - **DECLARES_METHOD** -> StanceDanceController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- StanceDanceController.StanceDanceController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- StanceDanceController.StanceDanceController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- StanceDanceController.StanceDanceController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- StanceDanceController.StanceDanceController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- StanceDanceController.StanceDanceController - **DECLARES_METHOD** -> StanceDanceController.StanceDanceController._onComponentAppearanceUpdate (Runtime class dictionary)
- StanceDanceController.StanceDanceController - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceController.statesEvents (Runtime property descriptor)
- StanceDanceController.StanceDanceController - **DECLARES_METHOD** -> StanceDanceController.StanceDanceController.tryUseActiveAbility (Runtime class dictionary)
- StanceDanceController.StanceDanceController - **DECLARES_METHOD** -> StanceDanceController.StanceDanceController.getMechanicState (Runtime class dictionary)
- StanceDanceController.StanceDanceController - **DECLARES_METHOD** -> StanceDanceController.StanceDanceController._onAppearanceReady (Runtime class dictionary)
- StanceDanceController.StanceDanceController - **DECLARES_METHOD** -> StanceDanceController.StanceDanceController._collectComponentParams (Runtime class dictionary)
- StanceDanceController.StanceDanceController - **DECLARES_METHOD** -> StanceDanceController.StanceDanceController.onDestroy (Runtime class dictionary)
- StanceDanceController.StanceDanceController - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceController.commandsEvents (Runtime property descriptor)
- StanceDanceController.StanceDanceController - **DECLARES_METHOD** -> StanceDanceController.StanceDanceController.trySwitchStance (Runtime class dictionary)
- StanceDanceController.StanceDanceController - **DECLARES_PROPERTY** -> StanceDanceController.StanceDanceController.vehicleMechanicKey (Runtime property descriptor)
- StanceDanceController.StanceDanceController - **DECLARES_METHOD** -> StanceDanceController.StanceDanceController.set_abilityState (Runtime class dictionary)
- StanceDanceController - **IMPORTS** -> BigWorld (Runtime module namespace reference)