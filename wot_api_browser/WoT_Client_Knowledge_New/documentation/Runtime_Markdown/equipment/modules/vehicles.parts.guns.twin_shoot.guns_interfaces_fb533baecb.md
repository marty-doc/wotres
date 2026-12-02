# vehicles.parts.guns.twin_shoot.guns_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.parts.guns.twin_shoot.guns_interfaces
- **Objects:** 17
- **Updated:** 2026-12-02 11:23:31

## Objects

### vehicles.parts.guns.twin_shoot.guns_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/parts/guns/twin_shoot/guns_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "IGunComponent", 
    "IGunShootingEvents", 
    "IGunShootingListener", 
    "ITwinShootGunComponent", 
    "ITwinShootingEvents", 
    "ITwinShootingEventsLogic", 
    "ITwinShootingListener", 
    "ITwinShootingListenerLogic", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.IGunComponent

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

### vehicles.parts.guns.twin_shoot.guns_interfaces.IGunComponent.shootingEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.IGunComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.IGunShootingEvents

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

### vehicles.parts.guns.twin_shoot.guns_interfaces.IGunShootingListener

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

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getActiveGunIndexes", 
    "getAfterShotDelay", 
    "getNextGunIndexes", 
    "isDoubleBarrelMode"
  ], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.getActiveGunIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.getAfterShotDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.getNextGunIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.isDoubleBarrelMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onActiveGunsUpdate", 
    "onAnimatedGunsUpdate", 
    "processNextGunsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic.processNextGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextGunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListener", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onActiveGunsUpdate", 
    "onAnimatedGunsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic.onActiveGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic.onAnimatedGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.parts.guns.twin_shoot.guns_interfaces.IGunComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.IGunComponent - **DECLARES_PROPERTY** -> vehicles.parts.guns.twin_shoot.guns_interfaces.IGunComponent.shootingEvents (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListener - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListener (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListener - **INHERITS** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.IGunShootingEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.IGunShootingEvents - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.getNextGunIndexes (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.getActiveGunIndexes (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.isDoubleBarrelMode (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent.getAfterShotDelay (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.IGunShootingListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.IGunShootingListener - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic.processNextGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEvents - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEvents - **INHERITS** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic.onActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic.onAnimatedGunsUpdate (Runtime class dictionary)