# cgf_components.crest_moving_effects_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/cgf_components.crest_moving_effects_component
- **Objects:** 34
- **Updated:** 2026-12-02 10:57:53

## Objects

### cgf_components.crest_moving_effects_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/crest_moving_effects_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "ContainersListener", 
    "CrestMovingEffectsComponent", 
    "Event", 
    "IMechanicStatesListenerLogic", 
    "IVehicleMechanicsTrackerListenerLogic", 
    "Sound3DComponent", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "eventHandler", 
    "logging", 
    "registerComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.ComponentProperty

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.crest_moving_effects_component.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.crest_moving_effects_component.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.crest_moving_effects_component.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.crest_moving_effects_component.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.ContainersListener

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.crest_moving_effects_component.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.ContainersListener"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.ContainersListener"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onStateTransition", 
    "soundMoveDown", 
    "soundMoveUp", 
    "soundStopDown", 
    "soundStopUp"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.crest_moving_effects_component.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.crest_moving_effects_component.Sound3DComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isPlaying", 
    "objectName", 
    "play", 
    "stop"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.Sound3DComponent.isPlaying

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isPlaying(self: Sound.Sound3DComponent) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.Sound3DComponent"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.Sound3DComponent.objectName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.crest_moving_effects_component.Sound3DComponent"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.Sound3DComponent.play

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

play(self: Sound.Sound3DComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.Sound3DComponent"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.Sound3DComponent.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: Sound.Sound3DComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_effects_component.Sound3DComponent"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### cgf_components.crest_moving_effects_component.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### cgf_components.crest_moving_effects_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching (Runtime class dictionary)
- cgf_components.crest_moving_effects_component - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components.crest_moving_effects_component.Sound3DComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.Sound3DComponent - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.Sound3DComponent.play (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.Sound3DComponent - **DECLARES_PROPERTY** -> cgf_components.crest_moving_effects_component.Sound3DComponent.objectName (Runtime property descriptor)
- cgf_components.crest_moving_effects_component.Sound3DComponent - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.Sound3DComponent.isPlaying (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.Sound3DComponent - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.Sound3DComponent.stop (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.crest_moving_effects_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.crest_moving_effects_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.crest_moving_effects_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.crest_moving_effects_component.ComponentProperty - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.crest_moving_effects_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.crest_moving_effects_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.crest_moving_effects_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.crest_moving_effects_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.crest_moving_effects_component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onMechanicComponentReleasing (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onStateTransition (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onMechanicComponentCatching (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.ContainersListener - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.ContainersListener.subscribeTo (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.ContainersListener - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.Event - **DECLARES_METHOD** -> cgf_components.crest_moving_effects_component.Event.clear (Runtime class dictionary)