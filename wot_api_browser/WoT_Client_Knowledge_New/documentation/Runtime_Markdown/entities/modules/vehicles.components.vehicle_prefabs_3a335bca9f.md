# vehicles.components.vehicle_prefabs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicles.components.vehicle_prefabs
- **Objects:** 35
- **Updated:** 2026-12-02 11:23:23

## Objects

### vehicles.components.vehicle_prefabs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/components/vehicle_prefabs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CGF", 
    "ContainersListener", 
    "IComponentLifeCycleListenerLogic", 
    "SequenceIDGenerator", 
    "VehicleMechanicPrefabSpawner", 
    "VehiclePrefabSetsSpawner", 
    "VehiclePrefabSpawner", 
    "_logger", 
    "absolute_import", 
    "createMechanicPrefabSpawner", 
    "eventHandler", 
    "loadAppearancePrefab", 
    "logging", 
    "partial", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.ContainersListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.ContainersListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.ContainersListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.components.vehicle_prefabs.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.components.vehicle_prefabs.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehicleMechanicPrefabSpawner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_PREFABS_SET_KEY", 
    "_getPrefabsSets"
  ], 
  "bases": [
    "vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehicleMechanicPrefabSpawner._getPrefabsSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.VehicleMechanicPrefabSpawner"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PREFABS_SET_KEY", 
    "_getPrefabPath", 
    "_getPrefabsSets"
  ], 
  "bases": [
    "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner._getPrefabPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor, skin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner._getPrefabsSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DEFAULT_OUTFIT", 
    "_VehiclePrefabSpawner__logMessage", 
    "_VehiclePrefabSpawner__onComponentPrefabLoaded", 
    "_VehiclePrefabSpawner__removePrefabRoot", 
    "_getPrefabPath", 
    "onComponentAppearanceReady", 
    "onComponentAppearanceReset", 
    "onComponentDestroyed", 
    "onComponentParamsCollected"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._VehiclePrefabSpawner__logMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logMethod, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._VehiclePrefabSpawner__onComponentPrefabLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sequenceID, root, _, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._VehiclePrefabSpawner__removePrefabRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._getPrefabPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor, skin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_prefabs.VehiclePrefabSpawner"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### vehicles.components.vehicle_prefabs.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.loadAppearancePrefab

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_prefabs.partial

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentAppearanceReady (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._VehiclePrefabSpawner__logMessage (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentAppearanceReset (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._VehiclePrefabSpawner__onComponentPrefabLoaded (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._getPrefabPath (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentDestroyed (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.VehiclePrefabSpawner.onComponentParamsCollected (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSpawner - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.VehiclePrefabSpawner._VehiclePrefabSpawner__removePrefabRoot (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner - **INHERITS** -> vehicles.components.vehicle_prefabs.VehiclePrefabSpawner (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner._getPrefabPath (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner._getPrefabsSets (Runtime class dictionary)
- vehicles.components.vehicle_prefabs - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicles.components.vehicle_prefabs - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- vehicles.components.vehicle_prefabs - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicles.components.vehicle_prefabs - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicles.components.vehicle_prefabs.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.SequenceIDGenerator - **DECLARES_PROPERTY** -> vehicles.components.vehicle_prefabs.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- vehicles.components.vehicle_prefabs.SequenceIDGenerator - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.SequenceIDGenerator.max (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.SequenceIDGenerator - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.SequenceIDGenerator.clear (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.SequenceIDGenerator - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.SequenceIDGenerator.next (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.SequenceIDGenerator - **DECLARES_PROPERTY** -> vehicles.components.vehicle_prefabs.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- vehicles.components.vehicle_prefabs.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.ContainersListener - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.ContainersListener - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.components.vehicle_prefabs - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.components.vehicle_prefabs.VehicleMechanicPrefabSpawner - **INHERITS** -> vehicles.components.vehicle_prefabs.VehiclePrefabSetsSpawner (Runtime class __bases__)
- vehicles.components.vehicle_prefabs.VehicleMechanicPrefabSpawner - **DECLARES_METHOD** -> vehicles.components.vehicle_prefabs.VehicleMechanicPrefabSpawner._getPrefabsSets (Runtime class dictionary)
- vehicles.components.vehicle_prefabs.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)