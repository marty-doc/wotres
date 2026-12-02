# vehicles.parts.guns.common.guns_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.parts.guns.common.guns_interfaces
- **Objects:** 28
- **Updated:** 2026-12-02 11:23:31

## Objects

### vehicles.parts.guns.common.guns_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/parts/guns/common/guns_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IGunComponent", 
    "IGunShootingEvents", 
    "IGunShootingEventsLogic", 
    "IGunShootingListener", 
    "IGunShootingListenerLogic", 
    "IVehicleGunSlotComponent", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer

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

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.attachCFGEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener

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

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener"
}

**Additional Topics:** Events and Handlers

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener"
}

**Additional Topics:** Events and Handlers

### vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener.unsubscribeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener"
}

**Additional Topics:** Events and Handlers

### vehicles.parts.guns.common.guns_interfaces.IGunComponent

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

### vehicles.parts.guns.common.guns_interfaces.IGunComponent.shootingEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents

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

### vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic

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

### vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IGunShootingListener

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

### vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic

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

### vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic.onMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getGunInstallationIndex", 
    "getVehicleSlotName"
  ], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent.getGunInstallationIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent.getVehicleSlotName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

## Relationships

- vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic.processAppearanceReset (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunComponent - **DECLARES_PROPERTY** -> vehicles.parts.guns.common.guns_interfaces.IGunComponent.shootingEvents (Runtime property descriptor)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingListener - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.parts.guns.common.guns_interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent.getGunInstallationIndex (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IVehicleGunSlotComponent.getVehicleSlotName (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.parts.guns.common.guns_interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)