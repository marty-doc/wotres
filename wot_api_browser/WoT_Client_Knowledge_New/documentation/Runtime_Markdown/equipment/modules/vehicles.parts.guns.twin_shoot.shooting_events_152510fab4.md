# vehicles.parts.guns.twin_shoot.shooting_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.parts.guns.twin_shoot.shooting_events
- **Objects:** 36
- **Updated:** 2026-12-02 11:23:31

## Objects

### vehicles.parts.guns.twin_shoot.shooting_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/parts/guns/twin_shoot/shooting_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "GunShootingCoreIntegration", 
    "GunShootingEvents", 
    "GunShootingEventsDebugger", 
    "ITwinShootingEventsLogic", 
    "ITwinShootingListenerLogic", 
    "TwinShootingCoreIntegration", 
    "TwinShootingEvents", 
    "TwinShootingEventsDebugger", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration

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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration.onMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents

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

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._GunShootingEvents__lateAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEventsDebugger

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

### vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingEventsLogic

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

### vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingEventsLogic.processNextGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextGunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingEventsLogic"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic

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

### vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic.onActiveGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic.onAnimatedGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingCoreIntegration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents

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

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__getAnimatedGunIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__lateActiveGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__lateAnimatedGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__needDelayGunsAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents"
}

**Additional Topics:** Animation, Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.processDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.processMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.processNextGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextGunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEventsDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_EVENTS_DEBUG_PREFIX"
  ], 
  "bases": [
    "vehicles.parts.guns.common.shooting_events.GunShootingEventsDebugger"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

## Relationships

- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEventsDebugger - **INHERITS** -> events_containers.components.common.events.ClientComponentEventsDebugger (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingEventsLogic.processNextGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEventsDebugger - **INHERITS** -> vehicles.parts.guns.common.shooting_events.GunShootingEventsDebugger (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **INHERITS** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **INHERITS** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__needDelayGunsAnimation (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__getAnimatedGunIndexes (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__lateActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents.processNextGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingEvents._TwinShootingEvents__lateAnimatedGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._getComponent (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processAppearanceReset (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents.lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingEvents._GunShootingEvents__lateAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration - **INHERITS** -> vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.GunShootingCoreIntegration.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingCoreIntegration - **INHERITS** -> vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.TwinShootingCoreIntegration - **INHERITS** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic.onActiveGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.twin_shoot.shooting_events.ITwinShootingListenerLogic.onAnimatedGunsUpdate (Runtime class dictionary)
- vehicles.parts.guns.twin_shoot.shooting_events - **IMPORTS** -> BigWorld (Runtime module namespace reference)