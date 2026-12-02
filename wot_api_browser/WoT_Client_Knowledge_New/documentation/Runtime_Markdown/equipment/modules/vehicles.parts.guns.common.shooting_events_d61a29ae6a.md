# vehicles.parts.guns.common.shooting_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.parts.guns.common.shooting_events
- **Objects:** 37
- **Updated:** 2026-12-02 11:23:31

## Objects

### vehicles.parts.guns.common.shooting_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/parts/guns/common/shooting_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ClientComponentEventsDebugger", 
    "ClientEventsContainer", 
    "GunShootingCoreIntegration", 
    "GunShootingEvents", 
    "GunShootingEventsDebugger", 
    "IGunShootingEventsLogic", 
    "IGunShootingListenerLogic", 
    "VehicleComponentEventsCoreIntegration", 
    "absolute_import", 
    "eventHandler", 
    "gun_events", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.ClientComponentEventsDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENTS_DEBUG_PREFIX", 
    "_getDebugPrefix"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### vehicles.parts.guns.common.shooting_events.ClientComponentEventsDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.ClientComponentEventsDebugger"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### vehicles.parts.guns.common.shooting_events.ClientEventsContainer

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

### vehicles.parts.guns.common.shooting_events.ClientEventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.ClientEventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.parts.guns.common.shooting_events.ClientEventsContainer._createLateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lateCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.ClientEventsContainer._createTimeIntervalEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.ClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.common.shooting_events.ClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onDiscreteShot", 
    "onMultiShot"
  ], 
  "bases": [
    "vehicles.components.component_events.VehicleComponentEventsCoreIntegration", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration.onMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_GunShootingEvents__lateAppearanceReady", 
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_getComponent", 
    "_lateSubscribe", 
    "destroy", 
    "lateSubscribe", 
    "processAppearanceReady", 
    "processAppearanceReset", 
    "processDiscreteShot", 
    "processMultiShot"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEvents._GunShootingEvents__lateAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEvents._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEvents._lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEvents.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEvents.processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEvents.processAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEvents.processDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEvents.processMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.shooting_events.GunShootingEventsDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_EVENTS_DEBUG_PREFIX"
  ], 
  "bases": [
    "events_containers.components.common.events.ClientComponentEventsDebugger"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "onAppearanceReady", 
    "onDiscreteShot", 
    "onMultiShot", 
    "processAppearanceReady", 
    "processAppearanceReset", 
    "processDiscreteShot", 
    "processMultiShot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic.processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic.processAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic.processDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic.processMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onAppearanceReady", 
    "onDiscreteShot", 
    "onMultiShot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicle Customization, Vehicles

### vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic.onMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.shooting_events.VehicleComponentEventsCoreIntegration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_attachToEventsContainer"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerCoreIntegration"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.parts.guns.common.shooting_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.shooting_events.VehicleComponentEventsCoreIntegration"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.parts.guns.common.shooting_events.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration - **INHERITS** -> vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.VehicleComponentEventsCoreIntegration - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainerCoreIntegration (Runtime class __bases__)
- vehicles.parts.guns.common.shooting_events.VehicleComponentEventsCoreIntegration - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.ClientComponentEventsDebugger - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- vehicles.parts.guns.common.shooting_events.ClientComponentEventsDebugger - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.ClientComponentEventsDebugger._getDebugPrefix (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents._getComponent (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents.processAppearanceReset (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents.lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents._GunShootingEvents__lateAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.IGunShootingEventsLogic.processAppearanceReset (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.IGunShootingListenerLogic.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events - **IMPORTS** -> cgf_events.gun_events (Runtime module namespace reference)
- vehicles.parts.guns.common.shooting_events.ClientEventsContainer - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- vehicles.parts.guns.common.shooting_events.ClientEventsContainer - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.common.shooting_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.parts.guns.common.shooting_events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- vehicles.parts.guns.common.shooting_events.ClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.parts.guns.common.shooting_events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.parts.guns.common.shooting_events - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.parts.guns.common.shooting_events.GunShootingEventsDebugger - **INHERITS** -> events_containers.components.common.events.ClientComponentEventsDebugger (Runtime class __bases__)