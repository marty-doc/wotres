# vehicles.entities.vehicle_trackers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.entities.vehicle_trackers
- **Objects:** 22
- **Updated:** 2026-12-02 11:23:23

## Objects

### vehicles.entities.vehicle_trackers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/entities/vehicle_trackers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IVehicleEntityTracker", 
    "IVehicleEntityTrackerListener", 
    "IVehicleEntityTrackerListenerLogic", 
    "UNKNOWN_VEHICLE_ID", 
    "VehicleEntityTracker", 
    "absolute_import", 
    "createVehicleEntityTracker", 
    "events", 
    "interfaces"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.IVehicleEntityTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, Vehicles

### vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onVehicleEntityCatching", 
    "onVehicleEntityReleasing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, Vehicles

### vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic.onVehicleEntityCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, Vehicles

### vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic.onVehicleEntityReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, Vehicles

### vehicles.entities.vehicle_trackers.UNKNOWN_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.VehicleEntityTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleEntityTracker__catchVehicleEntity", 
    "_VehicleEntityTracker__invalidateVehicleEntity", 
    "_VehicleEntityTracker__lateVehicleEntityHandler", 
    "_VehicleEntityTracker__releaseVehicleEntity", 
    "destroy", 
    "lateSubscribe", 
    "onVehicleDestroyed", 
    "onVehicleEntityCreated", 
    "startTracking", 
    "stopTracking", 
    "trackedVehicle", 
    "unsubscribe", 
    "updateTracking"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__catchVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__invalidateVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Security and Validation, Vehicles

### vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__lateVehicleEntityHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, Vehicles

### vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__releaseVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Damage and Destruction, Vehicles

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, Vehicles

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.onVehicleDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Damage and Destruction, Vehicles

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.onVehicleEntityCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.startTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.stopTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.trackedVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, Vehicles

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.updateTracking

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.createVehicleEntityTracker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleID=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

## Relationships

- vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListener - **INHERITS** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers - **IMPORTS** -> vehicles.entities.vehicle_trackers.interfaces (Runtime module namespace reference)
- vehicles.entities.vehicle_trackers.IVehicleEntityTracker - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.IVehicleEntityTracker - **INHERITS** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic.onVehicleEntityCatching (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic.onVehicleEntityReleasing (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **INHERITS** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_PROPERTY** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker.trackedVehicle (Runtime property descriptor)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker.startTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__invalidateVehicleEntity (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker.onVehicleEntityCreated (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker.updateTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker.stopTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker.unsubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker.onVehicleDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker.lateSubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__catchVehicleEntity (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__lateVehicleEntityHandler (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker.destroy (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__releaseVehicleEntity (Runtime class dictionary)
- vehicles.entities.vehicle_trackers - **IMPORTS** -> vehicles.entities.vehicle_trackers.events (Runtime module namespace reference)