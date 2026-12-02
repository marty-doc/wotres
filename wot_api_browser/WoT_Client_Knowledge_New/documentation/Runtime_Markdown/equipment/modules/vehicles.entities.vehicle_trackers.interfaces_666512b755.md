# vehicles.entities.vehicle_trackers.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.entities.vehicle_trackers.interfaces
- **Objects:** 23
- **Updated:** 2026-12-02 11:23:23

## Objects

### vehicles.entities.vehicle_trackers.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/entities/vehicle_trackers/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IVehicleEntityTracker", 
    "IVehicleEntityTrackerListener", 
    "IVehicleEntityTrackerListenerLogic", 
    "IVehicleEntityTrackerLogic", 
    "UNKNOWN_VEHICLE_ID", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer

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

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.attachCFGEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, Vehicles

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener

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

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener"
}

**Additional Topics:** Events and Handlers

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener"
}

**Additional Topics:** Events and Handlers

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener.unsubscribeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener"
}

**Additional Topics:** Events and Handlers

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTracker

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

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListener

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

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic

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

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic.onVehicleEntityCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, Vehicles

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic.onVehicleEntityReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, Vehicles

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "onVehicleEntityCatching", 
    "onVehicleEntityReleasing", 
    "startTracking", 
    "stopTracking", 
    "trackedVehicle", 
    "updateTracking"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.startTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.stopTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.trackedVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.updateTracking

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.entities.vehicle_trackers.interfaces.UNKNOWN_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

## Relationships

- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListener - **INHERITS** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTracker - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTracker - **INHERITS** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic.onVehicleEntityCatching (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic.onVehicleEntityReleasing (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic - **DECLARES_PROPERTY** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.trackedVehicle (Runtime property descriptor)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.startTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.updateTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.stopTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)