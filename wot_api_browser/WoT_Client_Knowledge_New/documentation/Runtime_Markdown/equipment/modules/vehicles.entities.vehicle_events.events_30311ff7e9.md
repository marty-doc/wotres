# vehicles.entities.vehicle_events.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.entities.vehicle_events.events
- **Objects:** 18
- **Updated:** 2026-12-02 11:23:23

## Objects

### vehicles.entities.vehicle_events.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/entities/vehicle_events/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ClientEventsContainer", 
    "ClientEventsContainerDebugger", 
    "IVehicleEventsLogic", 
    "VehicleEvents", 
    "VehicleEventsDebugger", 
    "absolute_import", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.entities.vehicle_events.events.ClientEventsContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_createLateEvent", 
    "_createTimeIntervalEvent", 
    "hasListeners"
  ], 
  "bases": [
    "events_container.EventsContainer", 
    "events_containers.common.containers.interfaces.IClientEventsContainer"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.entities.vehicle_events.events.ClientEventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.entities.vehicle_events.events.ClientEventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.entities.vehicle_events.events.ClientEventsContainer._createLateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lateCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.entities.vehicle_events.events.ClientEventsContainer._createTimeIntervalEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.entities.vehicle_events.events.ClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_getDebugPrefix", 
    "_shouldHandle"
  ], 
  "bases": [
    "events_debugger.EventsDebugger"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger._shouldHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.entities.vehicle_events.events.IVehicleEventsLogic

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

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.entities.vehicle_events.events.IVehicleEventsLogic.collectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.events.IVehicleEventsLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.entities.vehicle_events.events.VehicleEvents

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

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.entities.vehicle_events.events.VehicleEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.events.VehicleEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.entities.vehicle_events.events.VehicleEvents.collectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.events.VehicleEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.entities.vehicle_events.events.VehicleEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.events.VehicleEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.entities.vehicle_events.events.VehicleEventsDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_getDebugPrefix"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.entities.vehicle_events.events.VehicleEventsDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.entities.vehicle_events.events.VehicleEventsDebugger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

## Relationships

- vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger - **INHERITS** -> events_debugger.EventsDebugger (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger._shouldHandle (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger._getDebugPrefix (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.VehicleEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.VehicleEvents - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.VehicleEvents - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.events.VehicleEvents.destroy (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.VehicleEvents - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.events.VehicleEvents.collectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.VehicleEvents - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.events.VehicleEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.VehicleEventsDebugger - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.VehicleEventsDebugger - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.events.VehicleEventsDebugger._getDebugPrefix (Runtime class dictionary)
- vehicles.entities.vehicle_events.events - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicles.entities.vehicle_events.events.IVehicleEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.IVehicleEventsLogic - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.events.IVehicleEventsLogic.collectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.ClientEventsContainer - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.ClientEventsContainer - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.entities.vehicle_events.events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.ClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.entities.vehicle_events.events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.entities.vehicle_events.events - **IMPORTS** -> typing (Runtime module namespace reference)