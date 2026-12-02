# cgf_components.rocket_acceleration_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.rocket_acceleration_component
- **Objects:** 44
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.rocket_acceleration_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/rocket_acceleration_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "DebugTextComponent", 
    "HAS_DEV_RESOURCES", 
    "IS_CLIENT", 
    "ROCKET_ACCELERATION_STATE", 
    "RocketAccelerationController", 
    "RocketAccelerationStateListener", 
    "RocketAccelerationSystem", 
    "RocketAccelerationTerrainEffect", 
    "SoundEvents", 
    "VSEComponent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "partial", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rocket_acceleration_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rocket_acceleration_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.rocket_acceleration_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.rocket_acceleration_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.DebugTextComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "addFrameText", 
    "setText"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Logging and Diagnostics

### cgf_components.rocket_acceleration_component.DebugTextComponent.addFrameText

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addFrameText(self: GameplayDebug.DebugTextComponent, arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.DebugTextComponent"
}

**Additional Topics:** Localization and Text, Equipment and Consumables, User Interface, Logging and Diagnostics

### cgf_components.rocket_acceleration_component.DebugTextComponent.setText

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setText(self: GameplayDebug.DebugTextComponent, arg0: unicode, arg1: Vector3, arg2: Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.DebugTextComponent"
}

**Additional Topics:** Localization and Text, Equipment and Consumables, User Interface, Logging and Diagnostics

### cgf_components.rocket_acceleration_component.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.ROCKET_ACCELERATION_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE", 
    "DEPLOYING", 
    "DISABLED", 
    "EMPTY", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.ROCKET_ACCELERATION_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.ROCKET_ACCELERATION_STATE"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_RocketAccelerationController__initAppearance", 
    "_RocketAccelerationController__onLoaded", 
    "_RocketAccelerationController__tryUpdatePrefab", 
    "cleanup", 
    "lifeCycleEvents", 
    "onDestroy", 
    "onLeaveWorld", 
    "sendStateToAllSubscribers", 
    "set_stateStatus", 
    "subscribe", 
    "tryActivate", 
    "unsubscribe", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController._RocketAccelerationController__initAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController._RocketAccelerationController__onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path, root, _, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController._RocketAccelerationController__tryUpdatePrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController.cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController.sendStateToAllSubscribers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController.subscribe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationStateListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "end", 
    "endDuration", 
    "idle", 
    "soundActiveNPC", 
    "soundActivePC", 
    "soundDisable", 
    "soundEmpty", 
    "soundReady", 
    "soundStopNPC", 
    "soundStopPC", 
    "sound_l", 
    "sound_r", 
    "start", 
    "startDuration", 
    "vseComponent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AccelerationActivated", 
    "AccelerationDeactivated", 
    "Reactions", 
    "RocketAccelerationControllerAccess", 
    "VSEComponentAccess", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.RocketAccelerationSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.RocketAccelerationTerrainEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "ground", 
    "sand", 
    "snow", 
    "stone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.rocket_acceleration_component.SoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ROCKET_ACCELERATION_ACTIVE_NPC", 
    "ROCKET_ACCELERATION_ACTIVE_PC", 
    "ROCKET_ACCELERATION_DISABLE", 
    "ROCKET_ACCELERATION_EMPTY", 
    "ROCKET_ACCELERATION_READY", 
    "ROCKET_ACCELERATION_STOP_NPC", 
    "ROCKET_ACCELERATION_STOP_PC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.rocket_acceleration_component.VSEComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "context", 
    "setInputParameter", 
    "setOptionalInputParam", 
    "setVariables", 
    "start", 
    "stop", 
    "triggerEvent"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.VSEComponent.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.VSEComponent.setInputParameter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Localization and Text

### cgf_components.rocket_acceleration_component.VSEComponent.setOptionalInputParam

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Localization and Text

### cgf_components.rocket_acceleration_component.VSEComponent.setVariables

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.VSEComponent.start

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

start(self: GenericComponents.VSEComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.VSEComponent.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: GenericComponents.VSEComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.VSEComponent.triggerEvent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.rocket_acceleration_component.VSEComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### cgf_components.rocket_acceleration_component._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.rocket_acceleration_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

## Relationships

- cgf_components.rocket_acceleration_component.RocketAccelerationStateListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.rocket_acceleration_component - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components.rocket_acceleration_component.SoundEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.VSEComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.VSEComponent - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.VSEComponent.start (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.VSEComponent - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.VSEComponent.triggerEvent (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.VSEComponent - **DECLARES_PROPERTY** -> cgf_components.rocket_acceleration_component.VSEComponent.context (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.VSEComponent - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.VSEComponent.setInputParameter (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.VSEComponent - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.VSEComponent.setOptionalInputParam (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.VSEComponent - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.VSEComponent.stop (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.VSEComponent - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.VSEComponent.setVariables (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.rocket_acceleration_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.rocket_acceleration_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.ComponentProperty - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.rocket_acceleration_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.rocket_acceleration_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.RocketAccelerationSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.RocketAccelerationSystem - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.RocketAccelerationSystem.update (Runtime class dictionary)
- cgf_components.rocket_acceleration_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.RocketAccelerationController._RocketAccelerationController__initAppearance (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.RocketAccelerationController.tryActivate (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_PROPERTY** -> cgf_components.rocket_acceleration_component.RocketAccelerationController.lifeCycleEvents (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.RocketAccelerationController.subscribe (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.RocketAccelerationController.sendStateToAllSubscribers (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.RocketAccelerationController.onDestroy (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.RocketAccelerationController.cleanup (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.RocketAccelerationController.onLeaveWorld (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.RocketAccelerationController._RocketAccelerationController__onLoaded (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_PROPERTY** -> cgf_components.rocket_acceleration_component.RocketAccelerationController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.RocketAccelerationController.unsubscribe (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.RocketAccelerationController._RocketAccelerationController__tryUpdatePrefab (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.RocketAccelerationController - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.RocketAccelerationController.set_stateStatus (Runtime class dictionary)
- cgf_components.rocket_acceleration_component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.rocket_acceleration_component.RocketAccelerationTerrainEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.DebugTextComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.rocket_acceleration_component.DebugTextComponent - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.DebugTextComponent.setText (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.DebugTextComponent - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.DebugTextComponent.addFrameText (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.ROCKET_ACCELERATION_STATE - **DECLARES_METHOD** -> cgf_components.rocket_acceleration_component.ROCKET_ACCELERATION_STATE.toString (Runtime class dictionary)
- cgf_components.rocket_acceleration_component.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.rocket_acceleration_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)