# vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events
- **Objects:** 32
- **Updated:** 2026-12-02 11:23:26

## Objects

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/public/mechanic_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "IMechanicStatesListenerLogic", 
    "LowChargeShotPublicStatesCoreIntegration", 
    "LowChargeShotPublicStatesEvents", 
    "LowChargeShotVisualState", 
    "MechanicStatesEvents", 
    "VehicleComponentEventsCoreIntegration", 
    "_INSTANT_ANIMATION_TIMESTAMP", 
    "_makeEvent", 
    "absolute_import", 
    "eventHandler", 
    "gun_events", 
    "postLowChargeShotInitialEvent", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Detection and Visibility, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LowChargeShotPublicStatesCoreIntegration__fullShotAnimationEnd", 
    "_LowChargeShotPublicStatesCoreIntegration__postLowChargeShotChangedEvent", 
    "onEventsContainerDestroy", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "vehicles.components.component_events.VehicleComponentEventsCoreIntegration", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration._LowChargeShotPublicStatesCoreIntegration__fullShotAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration"
}

**Additional Topics:** Animation, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration._LowChargeShotPublicStatesCoreIntegration__postLowChargeShotChangedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration.onEventsContainerDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createCoreIntegration"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotVisualState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FULL_SHOT", 
    "NONE", 
    "QUICK_SHOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_MechanicStatesEvents__lateStateObservation", 
    "_MechanicStatesEvents__lateStatePrepared", 
    "_MechanicStatesEvents__tickState", 
    "_createEventsDebugger", 
    "_getComponent", 
    "_isStateTransition", 
    "destroy", 
    "lateSubscribe", 
    "processStatePrepared", 
    "updateMechanicState"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents._isStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents.processStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents.updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.VehicleComponentEventsCoreIntegration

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.VehicleComponentEventsCoreIntegration"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events._INSTANT_ANIMATION_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Animation, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events._makeEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quickShot=, fullShot=, fullShotChangeTime=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.postLowChargeShotInitialEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (visualState, spaceID, vehicleID, slotName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.VehicleComponentEventsCoreIntegration - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainerCoreIntegration (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.VehicleComponentEventsCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotVisualState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events - **IMPORTS** -> cgf_events.gun_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration - **INHERITS** -> vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration._LowChargeShotPublicStatesCoreIntegration__fullShotAnimationEnd (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.LowChargeShotPublicStatesCoreIntegration._LowChargeShotPublicStatesCoreIntegration__postLowChargeShotChangedEvent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents._isStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events.MechanicStatesEvents.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events - **IMPORTS** -> BigWorld (Runtime module namespace reference)