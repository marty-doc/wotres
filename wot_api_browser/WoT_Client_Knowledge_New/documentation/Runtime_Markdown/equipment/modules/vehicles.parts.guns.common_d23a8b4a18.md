# vehicles.parts.guns.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.parts.guns.common
- **Objects:** 41
- **Updated:** 2026-12-02 11:23:30

## Objects

### vehicles.parts.guns.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/parts/guns/common/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "GunShootingCoreIntegration", 
    "GunShootingCustomIntegrations", 
    "GunShootingEvents", 
    "GunShootingEventsDebugger", 
    "IGunComponent", 
    "IGunShootingEvents", 
    "IGunShootingEventsLogic", 
    "IGunShootingListener", 
    "IGunShootingListenerLogic", 
    "absolute_import", 
    "activateEventsContainer", 
    "createGunShootingEvents", 
    "custom_integrations", 
    "guns_interfaces", 
    "shooting_events", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.common.GunShootingCoreIntegration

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

**Additional Topics:** Vehicles

### vehicles.parts.guns.common.GunShootingCoreIntegration.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingCoreIntegration"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.common.GunShootingCoreIntegration.onMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingCoreIntegration"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.common.GunShootingCustomIntegrations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_processAvatarSingleDiscreteShot", 
    "isAppearanceReady", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "onAppearanceReady", 
    "onDiscreteShot", 
    "onEventsContainerDestroy", 
    "onMultiShot"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.common.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.GunShootingCustomIntegrations.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicles.parts.guns.common.GunShootingCustomIntegrations.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.common.GunShootingCustomIntegrations.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.common.GunShootingCustomIntegrations.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicles.parts.guns.common.GunShootingCustomIntegrations.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.common.GunShootingCustomIntegrations.onEventsContainerDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.parts.guns.common.GunShootingCustomIntegrations.onMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.common.GunShootingEvents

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

### vehicles.parts.guns.common.GunShootingEvents._GunShootingEvents__lateAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Vehicles

### vehicles.parts.guns.common.GunShootingEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.GunShootingEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.parts.guns.common.GunShootingEvents._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.parts.guns.common.GunShootingEvents._lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.GunShootingEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.parts.guns.common.GunShootingEvents.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.GunShootingEvents.processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.GunShootingEvents.processAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.GunShootingEvents.processDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.GunShootingEvents.processMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.GunShootingEventsDebugger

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

### vehicles.parts.guns.common.IGunComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "shootingEvents"
  ], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.common.IGunComponent.shootingEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.common.IGunComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.parts.guns.common.IGunShootingEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.IGunShootingEventsLogic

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

### vehicles.parts.guns.common.IGunShootingEventsLogic.processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.IGunShootingEventsLogic"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.IGunShootingEventsLogic.processAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.IGunShootingEventsLogic"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.IGunShootingEventsLogic.processDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.IGunShootingEventsLogic"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.IGunShootingEventsLogic.processMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.IGunShootingEventsLogic"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.IGunShootingListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.IGunShootingListenerLogic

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

### vehicles.parts.guns.common.IGunShootingListenerLogic.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.IGunShootingListenerLogic"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Vehicles

### vehicles.parts.guns.common.IGunShootingListenerLogic.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.IGunShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.IGunShootingListenerLogic.onMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.IGunShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.createGunShootingEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.parts.guns.common.GunShootingEventsDebugger - **INHERITS** -> events_containers.components.common.events.ClientComponentEventsDebugger (Runtime class __bases__)
- vehicles.parts.guns.common.IGunShootingEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.common.IGunShootingEvents - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.common - **IMPORTS** -> vehicles.parts.guns.common.shooting_events (Runtime module namespace reference)
- vehicles.parts.guns.common.IGunComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- vehicles.parts.guns.common.IGunComponent - **DECLARES_PROPERTY** -> vehicles.parts.guns.common.IGunComponent.shootingEvents (Runtime property descriptor)
- vehicles.parts.guns.common.IGunShootingEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.IGunShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.IGunShootingEventsLogic.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.IGunShootingEventsLogic.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.IGunShootingEventsLogic.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.IGunShootingEventsLogic.processAppearanceReset (Runtime class dictionary)
- vehicles.parts.guns.common - **IMPORTS** -> vehicles.parts.guns.common.custom_integrations (Runtime module namespace reference)
- vehicles.parts.guns.common.GunShootingCoreIntegration - **INHERITS** -> vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.parts.guns.common.GunShootingCoreIntegration - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.common.GunShootingCoreIntegration - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingCoreIntegration.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCoreIntegration - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingCoreIntegration.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.parts.guns.common.IGunShootingListener - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.common - **IMPORTS** -> vehicles.parts.guns.common.guns_interfaces (Runtime module namespace reference)
- vehicles.parts.guns.common - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.parts.guns.common.GunShootingCustomIntegrations - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.parts.guns.common.GunShootingCustomIntegrations - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.common.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingCustomIntegrations.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingCustomIntegrations.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingCustomIntegrations.isObservedVehicle (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingCustomIntegrations.isPlayerVehicle (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingCustomIntegrations.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingCustomIntegrations.isAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingCustomIntegrations.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.IGunShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.IGunShootingListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.IGunShootingListenerLogic.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.IGunShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.IGunShootingListenerLogic.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.common.GunShootingEvents - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.common.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingEvents._getComponent (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingEvents.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingEvents.processAppearanceReset (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingEvents.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingEvents.lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.common.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.common.GunShootingEvents._GunShootingEvents__lateAppearanceReady (Runtime class dictionary)