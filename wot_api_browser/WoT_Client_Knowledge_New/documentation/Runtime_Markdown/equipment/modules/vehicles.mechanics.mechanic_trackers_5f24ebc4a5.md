# vehicles.mechanics.mechanic_trackers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_trackers
- **Objects:** 24
- **Updated:** 2026-12-02 11:23:30

## Objects

### vehicles.mechanics.mechanic_trackers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_trackers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IVehicleMechanicsTracker", 
    "IVehicleMechanicsTrackerListener", 
    "IVehicleMechanicsTrackerListenerLogic", 
    "VehicleMechanicsTracker", 
    "absolute_import", 
    "createVehicleMechanicsTracker", 
    "tracker_events", 
    "tracker_interfaces", 
    "typing"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTracker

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

### vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListener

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

### vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic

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

### vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleMechanicsTracker__catchMechanicComponent", 
    "_VehicleMechanicsTracker__catchMechanicComponents", 
    "_VehicleMechanicsTracker__lateMechanicComponentHandler", 
    "_VehicleMechanicsTracker__lateMechanicComponentsUpdate", 
    "_VehicleMechanicsTracker__releaseMechanicComponent", 
    "_VehicleMechanicsTracker__releaseMechanicComponents", 
    "destroy", 
    "getTrackedComponent", 
    "lateSubscribe", 
    "onComponentDestroyed", 
    "onDynamicComponentCreated", 
    "onVehicleEntityCatching", 
    "onVehicleEntityReleasing", 
    "trackedComponents", 
    "unsubscribe"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Damage and Destruction, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.getTrackedComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Events and Handlers, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onVehicleEntityCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onVehicleEntityReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.trackedComponents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

**Additional Topics:** Events and Handlers, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.createVehicleMechanicsTracker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (trackedMechanics)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

## Relationships

- vehicles.mechanics.mechanic_trackers - **IMPORTS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces (Runtime module namespace reference)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListener - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers - **IMPORTS** -> vehicles.mechanics.mechanic_trackers.tracker_events (Runtime module namespace reference)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTracker - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTracker - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentHandler (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponents (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentsUpdate (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.unsubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.trackedComponents (Runtime property descriptor)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.getTrackedComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onVehicleEntityReleasing (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onVehicleEntityCatching (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onDynamicComponentCreated (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponents (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.destroy (Runtime class dictionary)