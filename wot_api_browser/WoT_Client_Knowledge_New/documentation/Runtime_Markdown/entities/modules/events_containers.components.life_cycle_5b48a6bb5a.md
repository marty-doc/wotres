# events_containers.components.life_cycle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/events_containers.components.life_cycle
- **Objects:** 26
- **Updated:** 2026-12-02 10:58:56

## Objects

### events_containers.components.life_cycle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/events_containers/components/life_cycle/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ComponentLifeCycleEvents", 
    "IComponentLifeCycleEvents", 
    "IComponentLifeCycleListener", 
    "IComponentLifeCycleListenerLogic", 
    "ILifeCycleComponent", 
    "absolute_import", 
    "activateEventsContainer", 
    "createComponentLifeCycleEvents", 
    "events", 
    "interfaces", 
    "isLifeCycleComponent", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.ComponentLifeCycleEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ComponentLifeCycleEvents__lateAppearanceReady", 
    "_ComponentLifeCycleEvents__lateParamsCollected", 
    "_createEventsDebugger", 
    "_getComponent", 
    "destroy", 
    "lateSubscribe", 
    "processAppearanceReady", 
    "processAppearanceReset", 
    "processComponentAvatarReady", 
    "processParamsCollected"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.ComponentLifeCycleEvents._ComponentLifeCycleEvents__lateAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.ComponentLifeCycleEvents._ComponentLifeCycleEvents__lateParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.ComponentLifeCycleEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### events_containers.components.life_cycle.ComponentLifeCycleEvents._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.ComponentLifeCycleEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.ComponentLifeCycleEvents.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.ComponentLifeCycleEvents.processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.ComponentLifeCycleEvents.processAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.ComponentLifeCycleEvents.processComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### events_containers.components.life_cycle.ComponentLifeCycleEvents.processParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.ComponentLifeCycleEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### events_containers.components.life_cycle.IComponentLifeCycleEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.IComponentLifeCycleListener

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.IComponentLifeCycleListenerLogic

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicle Customization, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicle Customization, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Events and Handlers, Damage and Destruction, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### events_containers.components.life_cycle.ILifeCycleComponent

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.ILifeCycleComponent.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.life_cycle.ILifeCycleComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.ILifeCycleComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.components.life_cycle.ILifeCycleComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.createComponentLifeCycleEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.life_cycle.isLifeCycleComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- events_containers.components.life_cycle.ILifeCycleComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.ILifeCycleComponent - **DECLARES_PROPERTY** -> events_containers.components.life_cycle.ILifeCycleComponent.lifeCycleEvents (Runtime property descriptor)
- events_containers.components.life_cycle.ILifeCycleComponent - **DECLARES_METHOD** -> events_containers.components.life_cycle.ILifeCycleComponent.getComponentParams (Runtime class dictionary)
- events_containers.components.life_cycle.IComponentLifeCycleListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.components.life_cycle.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- events_containers.components.life_cycle.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- events_containers.components.life_cycle.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- events_containers.components.life_cycle.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> events_containers.components.life_cycle.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.IComponentLifeCycleListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- events_containers.components.life_cycle.IComponentLifeCycleListener - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- events_containers.components.life_cycle - **IMPORTS** -> events_containers.components.life_cycle.interfaces (Runtime module namespace reference)
- events_containers.components.life_cycle.IComponentLifeCycleEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- events_containers.components.life_cycle.IComponentLifeCycleEvents - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic (Runtime class __bases__)
- events_containers.components.life_cycle.ComponentLifeCycleEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- events_containers.components.life_cycle.ComponentLifeCycleEvents - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleEventsLogic (Runtime class __bases__)
- events_containers.components.life_cycle.ComponentLifeCycleEvents - **DECLARES_METHOD** -> events_containers.components.life_cycle.ComponentLifeCycleEvents.processComponentAvatarReady (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents - **DECLARES_METHOD** -> events_containers.components.life_cycle.ComponentLifeCycleEvents.processAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents - **DECLARES_METHOD** -> events_containers.components.life_cycle.ComponentLifeCycleEvents._ComponentLifeCycleEvents__lateParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents - **DECLARES_METHOD** -> events_containers.components.life_cycle.ComponentLifeCycleEvents._createEventsDebugger (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents - **DECLARES_METHOD** -> events_containers.components.life_cycle.ComponentLifeCycleEvents.lateSubscribe (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents - **DECLARES_METHOD** -> events_containers.components.life_cycle.ComponentLifeCycleEvents._getComponent (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents - **DECLARES_METHOD** -> events_containers.components.life_cycle.ComponentLifeCycleEvents.processParamsCollected (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents - **DECLARES_METHOD** -> events_containers.components.life_cycle.ComponentLifeCycleEvents.destroy (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents - **DECLARES_METHOD** -> events_containers.components.life_cycle.ComponentLifeCycleEvents.processAppearanceReset (Runtime class dictionary)
- events_containers.components.life_cycle.ComponentLifeCycleEvents - **DECLARES_METHOD** -> events_containers.components.life_cycle.ComponentLifeCycleEvents._ComponentLifeCycleEvents__lateAppearanceReady (Runtime class dictionary)
- events_containers.components.life_cycle - **IMPORTS** -> typing (Runtime module namespace reference)
- events_containers.components.life_cycle - **IMPORTS** -> events_containers.components.life_cycle.events (Runtime module namespace reference)