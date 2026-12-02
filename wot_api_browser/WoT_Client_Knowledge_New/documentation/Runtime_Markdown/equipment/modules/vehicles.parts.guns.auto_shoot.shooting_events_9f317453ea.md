# vehicles.parts.guns.auto_shoot.shooting_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.parts.guns.auto_shoot.shooting_events
- **Objects:** 61
- **Updated:** 2026-12-02 11:23:30

## Objects

### vehicles.parts.guns.auto_shoot.shooting_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/parts/guns/auto_shoot/shooting_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AutoShootingCoreIntegration", 
    "AutoShootingEvents", 
    "AutoShootingEventsDebugger", 
    "BigWorld", 
    "CONTINUOUS_ACTIVATION_DELTA", 
    "CallbackDelayer", 
    "GunShootingCoreIntegration", 
    "GunShootingEvents", 
    "GunShootingEventsDebugger", 
    "IAutoShootingEventsLogic", 
    "IAutoShootingListenerLogic", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "eventHandler", 
    "gun_events", 
    "math_utils", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onShotRateUpdate"
  ], 
  "bases": [
    "vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration.onContinuousBurstActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration.onContinuousBurstDeactivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration.onShotRateUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_AutoShootingEvents__activateBurst", 
    "_AutoShootingEvents__activateContinuousBurst", 
    "_AutoShootingEvents__deactivateBurst", 
    "_AutoShootingEvents__deactivateContinuousBurst", 
    "_AutoShootingEvents__destroyBurst", 
    "_AutoShootingEvents__lateBurstActivation", 
    "_AutoShootingEvents__lateContinuousBurstActivation", 
    "_AutoShootingEvents__lateShotRateUpdate", 
    "_AutoShootingEvents__needDelayContinuousBurst", 
    "_AutoShootingEvents__switchBurstPhase", 
    "_AutoShootingEvents__tryActivateContinuousBurst", 
    "_AutoShootingEvents__updateContinuousBurst", 
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_lateSubscribe", 
    "destroy", 
    "processAppearanceReady", 
    "processDiscreteShot", 
    "updateAutoShootingState"
  ], 
  "bases": [
    "vehicles.parts.guns.common.shooting_events.GunShootingEvents", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__activateBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isContinuousBurst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__activateContinuousBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__deactivateBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isContinuousInProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__deactivateContinuousBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__destroyBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__lateBurstActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__lateContinuousBurstActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__lateShotRateUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__needDelayContinuousBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__switchBurstPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isContinuousBurst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__tryActivateContinuousBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__updateContinuousBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.processDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.updateAutoShootingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEventsDebugger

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
    "vehicles.parts.guns.common.shooting_events.GunShootingEventsDebugger"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.CONTINUOUS_ACTIVATION_DELTA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Damage and Destruction, Timers and Scheduling

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration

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

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration.onMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents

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

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._GunShootingEvents__lateAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEventsDebugger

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

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingEventsLogic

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

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingEventsLogic.updateAutoShootingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingEventsLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic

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

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onBurstActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onBurstDeactivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onContinuousBurstActivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onContinuousBurstDeactivation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onContinuousBurstUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onShotRateUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.parts.guns.auto_shoot.shooting_events.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration - **INHERITS** -> vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingCoreIntegration.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEventsDebugger - **INHERITS** -> events_containers.components.common.events.ClientComponentEventsDebugger (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **INHERITS** -> vehicles.parts.guns.common.shooting_events.GunShootingEvents (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **INHERITS** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__needDelayContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__destroyBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__deactivateBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__lateBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__deactivateContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__updateContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__lateContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__activateBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__tryActivateContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__lateShotRateUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.updateAutoShootingState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__switchBurstPhase (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEvents._AutoShootingEvents__activateContinuousBurst (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onContinuousBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onContinuousBurstUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingListenerLogic.onShotRateUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunShootingEventsLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._getComponent (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processAppearanceReset (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.processMultiShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.destroy (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents.lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._lateSubscribe (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.GunShootingEvents._GunShootingEvents__lateAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events - **IMPORTS** -> math_utils (Runtime module namespace reference)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.delayCallback (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.destroy (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.CallbackDelayer.stopCallback (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration - **INHERITS** -> vehicles.parts.guns.common.shooting_events.GunShootingCoreIntegration (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration - **INHERITS** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration.onContinuousBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration.onContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingCoreIntegration.onShotRateUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events - **IMPORTS** -> cgf_events.gun_events (Runtime module namespace reference)
- vehicles.parts.guns.auto_shoot.shooting_events.AutoShootingEventsDebugger - **INHERITS** -> vehicles.parts.guns.common.shooting_events.GunShootingEventsDebugger (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingEventsLogic - **DECLARES_METHOD** -> vehicles.parts.guns.auto_shoot.shooting_events.IAutoShootingEventsLogic.updateAutoShootingState (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.shooting_events - **IMPORTS** -> BigWorld (Runtime module namespace reference)