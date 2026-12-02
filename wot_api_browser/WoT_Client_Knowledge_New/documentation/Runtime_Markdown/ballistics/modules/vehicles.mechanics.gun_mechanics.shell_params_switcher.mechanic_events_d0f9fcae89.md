# vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events
- **Objects:** 27
- **Updated:** 2026-12-02 11:23:27

## Objects

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "IMechanicStatesListenerLogic", 
    "MechanicStatesEvents", 
    "ShellParamsSwitcherStatesCoreIntegration", 
    "ShellParamsSwitcherStatesEvents", 
    "VehicleComponentEventsCoreIntegration", 
    "absolute_import", 
    "eventHandler", 
    "gun_events", 
    "last_cached_method", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Detection and Visibility, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents._isStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents.processStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents.updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShellParamsSwitcherStatesCoreIntegration__postShellParamsSwitcherChangedEvent", 
    "onStateObservation", 
    "onStatePrepared"
  ], 
  "bases": [
    "vehicles.components.component_events.VehicleComponentEventsCoreIntegration", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration._ShellParamsSwitcherStatesCoreIntegration__postShellParamsSwitcherChangedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (this, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.VehicleComponentEventsCoreIntegration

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.VehicleComponentEventsCoreIntegration"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.last_cached_method

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.VehicleComponentEventsCoreIntegration - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainerCoreIntegration (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.VehicleComponentEventsCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration - **INHERITS** -> vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration._ShellParamsSwitcherStatesCoreIntegration__postShellParamsSwitcherChangedEvent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.ShellParamsSwitcherStatesCoreIntegration.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events - **IMPORTS** -> cgf_events.gun_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents._isStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events.MechanicStatesEvents.updateMechanicState (Runtime class dictionary)