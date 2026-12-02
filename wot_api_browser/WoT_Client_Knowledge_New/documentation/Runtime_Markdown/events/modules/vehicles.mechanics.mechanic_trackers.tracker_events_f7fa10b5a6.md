# vehicles.mechanics.mechanic_trackers.tracker_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_trackers.tracker_events
- **Objects:** 56
- **Updated:** 2026-12-02 11:23:30

## Objects

### vehicles.mechanics.mechanic_trackers.tracker_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ClientEventsContainer", 
    "ContainersListener", 
    "IComponentLifeCycleListenerLogic", 
    "IVehicleEventsListenerLogic", 
    "IVehicleMechanicsTrackerLogic", 
    "TRACKABLE_VEHICLE_MECHANICS", 
    "VehicleMechanicsTracker", 
    "_TrackableComponentCriteria", 
    "absolute_import", 
    "eventHandler", 
    "getVehicleMechanicsComponents", 
    "isLifeCycleComponent", 
    "isValidMechanicComponent", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createLateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lateCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createTimeIntervalEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener"
}

### vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener"
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "onComponentAppearanceReady", 
    "onComponentAppearanceReset", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic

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

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onCollectShotParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onDiscreteShotDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onShowDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, damageFactor, lastMaterialIsShield)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onVehicleDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onVehicleHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth, oldHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic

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

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic.getTrackedComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic.trackedComponents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker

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

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.getTrackedComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onVehicleEntityCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onVehicleEntityReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.trackedComponents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events._TrackableComponentCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.getVehicleMechanicsComponents

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.isLifeCycleComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.isValidMechanicComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_trackers.tracker_events.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### vehicles.mechanics.mechanic_trackers.tracker_events.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

## Relationships

- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicles.mechanics.mechanic_trackers.tracker_events._TrackableComponentCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic - **INHERITS** -> vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic.trackedComponents (Runtime property descriptor)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic.getTrackedComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentHandler (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponents (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentsUpdate (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.unsubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.trackedComponents (Runtime property descriptor)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.getTrackedComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onVehicleEntityReleasing (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onVehicleEntityCatching (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onDynamicComponentCreated (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponents (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onCollectAmmoStates (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onSiegeStateUpdated (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onVehicleHealthChanged (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onDynamicComponentCreated (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onCollectShotParams (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onAppearanceReset (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onCurrentShellChanged (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onDynamicComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onVehicleDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onShowDamageFromShot (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onDiscreteShotDone (Runtime class dictionary)