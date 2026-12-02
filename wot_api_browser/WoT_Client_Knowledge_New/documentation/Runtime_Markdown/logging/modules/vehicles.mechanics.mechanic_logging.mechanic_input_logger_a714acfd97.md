# vehicles.mechanics.mechanic_logging.mechanic_input_logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_logging.mechanic_input_logger
- **Objects:** 35
- **Updated:** 2026-12-02 11:23:29

## Objects

### vehicles.mechanics.mechanic_logging.mechanic_input_logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_logging/mechanic_input_logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BigWorld", 
    "ContainersListener", 
    "IComponentLifeCycleListenerLogic", 
    "Input", 
    "InputLayer", 
    "InputLogActions", 
    "InputTriggerPressed", 
    "KeyInputAction", 
    "MechanicInputLogger", 
    "MetricsLogger", 
    "TriggerEvent", 
    "_MECHANIC_INPUT_LOGGING_FEATURE_NAME", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "eventHandler", 
    "json", 
    "logging", 
    "noexcept", 
    "partial", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "onComponentAppearanceReady", 
    "onComponentAppearanceReset", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLayer

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  AVATAR_INPUT_LAYER

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AVATAR_INPUT_LAYER", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLayer.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLayer"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "TRIGGERED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLogActions"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputTriggerPressed

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Input.InputTrigger"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "bindEventReaction", 
    "setPredicate", 
    "unbindEventReaction"
  ], 
  "bases": [
    "Input.InputAction"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction.bindEventReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

bindEventReaction(self: Input.KeyInputAction, triggerEvent: Input.TriggerEvent, reaction: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction.setPredicate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPredicate(self: Input.KeyInputAction, predicate: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction.unbindEventReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

unbindEventReaction(self: Input.KeyInputAction, triggerEvent: Input.TriggerEvent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_INPUT_PROFILE_NAME", 
    "destroy", 
    "log", 
    "onComponentDestroyed", 
    "start"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger"
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger"
}

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.TriggerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  Started

  Canceled

  Completed

  OnProcess

  Triggered

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Canceled", 
    "Completed", 
    "OnProcess", 
    "Started", 
    "Triggered", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Platform and System Integration

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.TriggerEvent.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_input_logger.TriggerEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger._MECHANIC_INPUT_LOGGING_FEATURE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

mechanic_input

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger._logger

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

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_logging.mechanic_input_logger.partial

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

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

## Relationships

- vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLogActions - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLogActions._member_type_ (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.start (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.log (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.MechanicInputLogger.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.TriggerEvent - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.TriggerEvent - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.TriggerEvent.name (Runtime property descriptor)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLayer - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLayer - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputLayer.name (Runtime property descriptor)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction - **INHERITS** -> Input.InputAction (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction.unbindEventReaction (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction.setPredicate (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.KeyInputAction.bindEventReaction (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger - **IMPORTS** -> Input (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger - **IMPORTS** -> constants (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger.log (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger.logOnce (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.MetricsLogger.stopAction (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger - **IMPORTS** -> json (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_logging.mechanic_input_logger.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging.mechanic_input_logger.InputTriggerPressed - **INHERITS** -> Input.InputTrigger (Runtime class __bases__)