# vehicles.entities.vehicle_events.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/vehicles.entities.vehicle_events.interfaces
- **Objects:** 30
- **Updated:** 2026-12-02 11:23:23

## Objects

### vehicles.entities.vehicle_events.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/entities/vehicle_events/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IVehicleEvents", 
    "IVehicleEventsListener", 
    "IVehicleEventsListenerLogic", 
    "IVehicleEventsLogic", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "attachCFGEvents", 
    "debugEvents", 
    "destroy", 
    "hasListeners", 
    "lateSubscribe", 
    "onEventsContainerDestroy", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.attachCFGEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics, Vehicles

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo", 
    "unsubscribeFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener"
}

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener"
}

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener.unsubscribeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener"
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEvents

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

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListener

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

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic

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

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onCollectShotParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onDiscreteShotDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onShowDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, damageFactor, lastMaterialIsShield)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onVehicleDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onVehicleHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth, oldHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "collectAmmoStates", 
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

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic.collectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onCollectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onSiegeStateUpdated (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onVehicleHealthChanged (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onDynamicComponentCreated (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onCollectShotParams (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onAppearanceReset (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onCurrentShellChanged (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onDynamicComponentDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onVehicleDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onShowDamageFromShot (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onDiscreteShotDone (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic.collectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IVehicleEvents - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListener - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)