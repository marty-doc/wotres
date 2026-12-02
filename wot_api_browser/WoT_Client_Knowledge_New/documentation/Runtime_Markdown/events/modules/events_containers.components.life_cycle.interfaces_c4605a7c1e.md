# events_containers.components.life_cycle.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/events_containers.components.life_cycle.interfaces
- **Objects:** 28
- **Updated:** 2026-12-02 10:58:56

## Objects

### events_containers.components.life_cycle.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/events_containers/components/life_cycle/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IComponentLifeCycleEvents", 
    "IComponentLifeCycleEventsLogic", 
    "IComponentLifeCycleListener", 
    "IComponentLifeCycleListenerLogic", 
    "ILifeCycleComponent", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IClientEventsContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "attachCFGEvents", 
    "debugEvents", 
    "destroy", 
    "hasListeners", 
    "lateSubscribe", 
    "onEventsContainerDestroy", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IClientEventsContainer.attachCFGEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IClientEventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IClientEventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### events_containers.components.life_cycle.interfaces.IClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IClientEventsContainer.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IClientEventsContainer.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IClientEventsContainerListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo", 
    "unsubscribeFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IClientEventsContainerListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainerListener"
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainerListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainerListener"
}

### events_containers.components.life_cycle.interfaces.IClientEventsContainerListener.unsubscribeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IClientEventsContainerListener"
}

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "onComponentAppearanceReady", 
    "onComponentAppearanceReset", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected", 
    "processAppearanceReady", 
    "processAppearanceReset", 
    "processComponentAvatarReady", 
    "processParamsCollected"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.ILifeCycleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getComponentParams", 
    "lifeCycleEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.ILifeCycleComponent.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.interfaces.ILifeCycleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.interfaces.ILifeCycleComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.components.life_cycle.interfaces.ILifeCycleComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListener - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEvents - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainer - **DECLARES_PROPERTY** -> events_containers.components.life_cycle.interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processComponentAvatarReady (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic.processAppearanceReset (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- events_containers.components.life_cycle.interfaces.ILifeCycleComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.ILifeCycleComponent - **DECLARES_PROPERTY** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent.lifeCycleEvents (Runtime property descriptor)
- events_containers.components.life_cycle.interfaces.ILifeCycleComponent - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent.getComponentParams (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- events_containers.components.life_cycle.interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> events_containers.components.life_cycle.interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)