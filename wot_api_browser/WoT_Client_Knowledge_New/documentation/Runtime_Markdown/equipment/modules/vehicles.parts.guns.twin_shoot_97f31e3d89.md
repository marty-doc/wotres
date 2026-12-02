# vehicles.parts.guns.twin_shoot

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.parts.guns.twin_shoot
- **Objects:** 29
- **Updated:** 2026-12-02 11:23:31

## Objects

### vehicles.parts.guns.twin_shoot

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/parts/guns/twin_shoot/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ITwinShootGunComponent", 
    "ITwinShootingEvents", 
    "ITwinShootingListener", 
    "TwinShootCustomIntegrations", 
    "TwinShootingEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createTwinShootingEvents", 
    "custom_integrations", 
    "guns_interfaces", 
    "shooting_events", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent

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

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getActiveGunIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.ITwinShootGunComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getAfterShotDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.ITwinShootGunComponent"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getNextGunIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.ITwinShootGunComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.isDoubleBarrelMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.ITwinShootGunComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Vehicles

### vehicles.parts.guns.twin_shoot.ITwinShootingEvents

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

### vehicles.parts.guns.twin_shoot.ITwinShootingListener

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

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TwinShootCustomIntegrations__processAvatarActiveGunsUpdate", 
    "_processAvatarSingleDiscreteShot", 
    "detailedGunState", 
    "onActiveGunsUpdate", 
    "onAnimatedGunsUpdate", 
    "onAppearanceReady"
  ], 
  "bases": [
    "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic"
  ]
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations._TwinShootCustomIntegrations__processAvatarActiveGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations._processAvatarSingleDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.detailedGunState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onActiveGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onAnimatedGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations"
}

**Additional Topics:** Vehicle Customization, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootingEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_TwinShootingEvents__getAnimatedGunIndexes", 
    "_TwinShootingEvents__lateActiveGunsUpdate", 
    "_TwinShootingEvents__lateAnimatedGunsUpdate", 
    "_TwinShootingEvents__needDelayGunsAnimation", 
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_lateSubscribe", 
    "destroy", 
    "processDiscreteShot", 
    "processMultiShot", 
    "processNextGunsUpdate"
  ], 
  "bases": [
    "vehicles.parts.guns.common.shooting_events.GunShootingEvents", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__getAnimatedGunIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__lateActiveGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__lateAnimatedGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__needDelayGunsAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

**Additional Topics:** Animation, Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootingEvents._lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootingEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootingEvents.processDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootingEvents.processMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.TwinShootingEvents.processNextGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextGunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.createTwinShootingEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations - **INHERITS** -> vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations - **INHERITS** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onAnimatedGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations._TwinShootCustomIntegrations__processAvatarActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations._processAvatarSingleDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations - **DECLARES_PROPERTY** -> vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.detailedGunState (Runtime property descriptor)
- vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootCustomIntegrations.onActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.ITwinShootGunComponent - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.ITwinShootGunComponent - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getNextGunIndexes (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.ITwinShootGunComponent - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getActiveGunIndexes (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.ITwinShootGunComponent - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.isDoubleBarrelMode (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.ITwinShootGunComponent - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.ITwinShootGunComponent.getAfterShotDelay (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot - **IMPORTS** -> vehicles.parts.guns.twin_shoot.custom_integrations (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot - **IMPORTS** -> vehicles.parts.guns.twin_shoot.shooting_events (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot - **IMPORTS** -> vehicles.parts.guns.twin_shoot.guns_interfaces (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot.ITwinShootingEvents - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.ITwinShootingEvents - **INHERITS** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **INHERITS** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **INHERITS** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__needDelayGunsAnimation (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootingEvents.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__getAnimatedGunIndexes (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__lateActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootingEvents.processNextGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.TwinShootingEvents._TwinShootingEvents__lateAnimatedGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.ITwinShootingListener - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListener (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.ITwinShootingListener - **INHERITS** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic (Runtime class __bases__)