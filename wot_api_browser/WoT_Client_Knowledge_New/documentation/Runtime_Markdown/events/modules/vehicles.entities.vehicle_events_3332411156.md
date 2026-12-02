# vehicles.entities.vehicle_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/vehicles.entities.vehicle_events
- **Objects:** 23
- **Updated:** 2026-12-02 11:23:23

## Objects

### vehicles.entities.vehicle_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/entities/vehicle_events/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "IVehicleEvents", 
    "IVehicleEventsListener", 
    "IVehicleEventsListenerLogic", 
    "VehicleEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createVehicleEvents", 
    "events", 
    "interfaces", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onCurrentShellChanged", 
    "onDiscreteShotDone", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onObserverVehicleDataUpdated", 
    "onShowDamageFromShot", 
    "onSiegeStateUpdated", 
    "onVehicleDestroyed", 
    "onVehicleHealthChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onCollectShotParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onDiscreteShotDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onShowDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, damageFactor, lastMaterialIsShield)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onVehicleDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onVehicleHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth, oldHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.VehicleEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createEventsDebugger", 
    "collectAmmoStates", 
    "destroy"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.VehicleEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.VehicleEvents"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### vehicles.entities.vehicle_events.VehicleEvents.collectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.VehicleEvents"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.VehicleEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.VehicleEvents"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.createVehicleEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onCollectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onSiegeStateUpdated (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onVehicleHealthChanged (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onDynamicComponentCreated (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onCollectShotParams (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onAppearanceReset (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onCurrentShellChanged (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onDynamicComponentDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onVehicleDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onShowDamageFromShot (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onDiscreteShotDone (Runtime class dictionary)
- vehicles.entities.vehicle_events.VehicleEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_events.VehicleEvents - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic (Runtime class __bases__)
- vehicles.entities.vehicle_events.VehicleEvents - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.VehicleEvents.destroy (Runtime class dictionary)
- vehicles.entities.vehicle_events.VehicleEvents - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.VehicleEvents.collectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_events.VehicleEvents - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.VehicleEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.entities.vehicle_events - **IMPORTS** -> vehicles.entities.vehicle_events.interfaces (Runtime module namespace reference)
- vehicles.entities.vehicle_events - **IMPORTS** -> vehicles.entities.vehicle_events.events (Runtime module namespace reference)
- vehicles.entities.vehicle_events.IVehicleEventsListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.entities.vehicle_events.IVehicleEventsListener - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_events - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.entities.vehicle_events.IVehicleEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_events.IVehicleEvents - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic (Runtime class __bases__)