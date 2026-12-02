# vehicles.mechanics.mechanic_trackers.tracker_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_trackers.tracker_interfaces
- **Objects:** 24
- **Updated:** 2026-12-02 11:23:30

## Objects

### vehicles.mechanics.mechanic_trackers.tracker_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_trackers/tracker_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IVehicleEntityTrackerListenerLogic", 
    "IVehicleMechanicsTracker", 
    "IVehicleMechanicsTrackerListener", 
    "IVehicleMechanicsTrackerListenerLogic", 
    "IVehicleMechanicsTrackerLogic", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer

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

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer.attachCFGEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener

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

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener"
}

**Additional Topics:** Events and Handlers

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener"
}

**Additional Topics:** Events and Handlers

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener.unsubscribeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener"
}

**Additional Topics:** Events and Handlers

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleEntityTrackerListenerLogic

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

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleEntityTrackerListenerLogic.onVehicleEntityCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleEntityTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleEntityTrackerListenerLogic.onVehicleEntityReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleEntityTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getTrackedComponent", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onMechanicComponentsUpdate", 
    "trackedComponents"
  ], 
  "bases": [
    "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic.getTrackedComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic.trackedComponents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

## Relationships

- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListener - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleEntityTrackerListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleEntityTrackerListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleEntityTrackerListenerLogic.onVehicleEntityCatching (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleEntityTrackerListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleEntityTrackerListenerLogic.onVehicleEntityReleasing (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic - **INHERITS** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic.trackedComponents (Runtime property descriptor)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic.getTrackedComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTracker - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTracker - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)