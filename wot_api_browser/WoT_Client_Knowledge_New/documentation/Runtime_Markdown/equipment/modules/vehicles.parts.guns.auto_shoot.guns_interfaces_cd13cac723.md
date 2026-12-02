# vehicles.parts.guns.auto_shoot.guns_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.parts.guns.auto_shoot.guns_interfaces
- **Objects:** 27
- **Updated:** 2026-12-02 11:23:30

## Objects

### vehicles.parts.guns.auto_shoot.guns_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IAutoShootDispersionState", 
    "IAutoShootGunComponent", 
    "IAutoShootGunComponentState", 
    "IAutoShootingEvents", 
    "IAutoShootingEventsLogic", 
    "IAutoShootingListener", 
    "IAutoShootingListenerLogic", 
    "IGunComponent", 
    "IGunShootingEvents", 
    "IGunShootingListener", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCurrentDispersionFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState.getCurrentDispersionFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState"
}

**Additional Topics:** Aiming and Accuracy, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getComponentState", 
    "getDispersionState"
  ], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent.getComponentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent.getDispersionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getDefaultShotRatePerSecond", 
    "getGroupShotInterval", 
    "getShotRatePerSecond", 
    "isContinuousShooting", 
    "isShooting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.getDefaultShotRatePerSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.getGroupShotInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.getShotRatePerSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.isContinuousShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.isShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "onBurstActivation", 
    "onBurstDeactivation", 
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onContinuousBurstUpdate", 
    "onShotRateUpdate", 
    "updateAutoShootingState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic.updateAutoShootingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListener", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "onBurstActivation", 
    "onBurstDeactivation", 
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onContinuousBurstUpdate", 
    "onShotRateUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onBurstActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onBurstDeactivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onContinuousBurstActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onContinuousBurstDeactivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onContinuousBurstUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onShotRateUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IGunComponent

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

### vehicles.parts.guns.auto_shoot.guns_interfaces.IGunComponent.shootingEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.auto_shoot.guns_interfaces.IGunComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.parts.guns.auto_shoot.guns_interfaces.IGunShootingEvents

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

### vehicles.parts.guns.auto_shoot.guns_interfaces.IGunShootingListener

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

## Relationships

- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.isShooting (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.getShotRatePerSecond (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.getDefaultShotRatePerSecond (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.isContinuousShooting (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState.getGroupShotInterval (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IGunComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IGunComponent - **DECLARES_PROPERTY** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IGunComponent.shootingEvents (Runtime property descriptor)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onContinuousBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onContinuousBurstUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic.onShotRateUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IGunShootingEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IGunShootingEvents - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IGunShootingListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IGunShootingListener - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEvents - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEvents - **INHERITS** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent.getComponentState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent.getDispersionState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState.getCurrentDispersionFactor (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic.updateAutoShootingState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListener - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListener (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListener - **INHERITS** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic (Runtime class __bases__)