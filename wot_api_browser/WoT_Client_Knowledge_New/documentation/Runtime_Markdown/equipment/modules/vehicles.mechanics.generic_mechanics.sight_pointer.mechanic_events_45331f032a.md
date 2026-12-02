# vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events
- **Objects:** 47
- **Updated:** 2026-12-02 11:23:25

## Objects

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ClientEventsContainerDebugger", 
    "IMechanicStatesListenerLogic", 
    "ISightPointerStatesEvents", 
    "MechanicStatesEvents", 
    "SIGHT_POINTER_STATE", 
    "SightPointerEventsDebugger", 
    "SightPointerStatesCoreIntegration", 
    "SightPointerStatesEvents", 
    "VISIBILITY", 
    "VehicleComponentEventsCoreIntegration", 
    "_LERP_DURATION", 
    "_OPACITY_MAX", 
    "_OPACITY_MIN", 
    "_VAR_SECTOR_MINSIZE", 
    "absolute_import", 
    "division", 
    "eventHandler", 
    "gun_events", 
    "math", 
    "postSightPointerSectorEvent", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_getDebugPrefix", 
    "_shouldHandle"
  ], 
  "bases": [
    "events_debugger.EventsDebugger"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger._shouldHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic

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

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Detection and Visibility, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ISightPointerStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "updateComponentParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ISightPointerStatesEvents.updateComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxAngle, minAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ISightPointerStatesEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents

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

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._isStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.processStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SIGHT_POINTER_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DISABLED", 
    "PREPARING", 
    "READY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SIGHT_POINTER_STATE._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SIGHT_POINTER_STATE"
}

**Additional Topics:** Events and Handlers, Localization and Text, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerEventsDebugger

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
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SightPointerStatesCoreIntegration__calcOpacity", 
    "_SightPointerStatesCoreIntegration__postMinSizeEvent", 
    "_SightPointerStatesCoreIntegration__postSectorLerpEvent", 
    "_SightPointerStatesCoreIntegration__updateSector", 
    "onEventsContainerDestroy", 
    "onStateObservation", 
    "onStatePrepared", 
    "updateComponentParams"
  ], 
  "bases": [
    "vehicles.components.component_events.VehicleComponentEventsCoreIntegration", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__calcOpacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angleDeg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__postMinSizeEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__postSectorLerpEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetWidth, targetDistance, targetOpacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__updateSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.onEventsContainerDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.updateComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxAngle, minAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "updateComponentParams"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
    "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents.updateComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxAngle, minAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VISIBILITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "MAX_RADIUS", 
    "MIN_RADIUS"
  ], 
  "bases": []
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VehicleComponentEventsCoreIntegration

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

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VehicleComponentEventsCoreIntegration"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events._LERP_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events._OPACITY_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events._OPACITY_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.06

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events._VAR_SECTOR_MINSIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sectorVision/minsize

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.postSightPointerSectorEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, entityID, slotName, targetWidth, targetDistance, targetOpacity, duration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VehicleComponentEventsCoreIntegration - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainerCoreIntegration (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VehicleComponentEventsCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger - **INHERITS** -> events_debugger.EventsDebugger (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger._shouldHandle (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger._getDebugPrefix (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ISightPointerStatesEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ISightPointerStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ISightPointerStatesEvents.updateComponentParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SIGHT_POINTER_STATE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SIGHT_POINTER_STATE - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SIGHT_POINTER_STATE._member_type_ (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._isStateTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration - **INHERITS** -> vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.updateComponentParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__postSectorLerpEvent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__calcOpacity (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__postMinSizeEvent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__updateSector (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerEventsDebugger - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events - **IMPORTS** -> cgf_events.gun_events (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents - **INHERITS** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents.updateComponentParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events - **IMPORTS** -> math (Runtime module namespace reference)