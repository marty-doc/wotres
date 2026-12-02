# vehicle_systems.components.terrain_circle_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicle_systems.components.terrain_circle_component
- **Objects:** 48
- **Updated:** 2026-12-02 11:23:20

## Objects

### vehicle_systems.components.terrain_circle_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/terrain_circle_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "MIN_OVER_TERRAIN_HEIGHT", 
    "MIN_UPDATE_INTERVAL", 
    "Math", 
    "TerrainCircleComponent", 
    "Vector2", 
    "absolute_import", 
    "g_logger", 
    "logging", 
    "math", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.terrain_circle_component.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.terrain_circle_component.MIN_OVER_TERRAIN_HEIGHT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.MIN_UPDATE_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CUT_OFF_ANGLE", 
    "_TerrainCircleComponent__attachAreaVisualToModel", 
    "_TerrainCircleComponent__create", 
    "_TerrainCircleComponent__detachAreaVisualFromModel", 
    "_TerrainCircleComponent__getUpdateInterval", 
    "_TerrainCircleComponent__removeMotor", 
    "_TerrainCircleComponent__setMotor", 
    "_TerrainCircleComponent__update", 
    "attach", 
    "configure", 
    "destroy", 
    "detach", 
    "isAttached", 
    "isVisible", 
    "setVisible"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__attachAreaVisualToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__detachAreaVisualFromModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__getUpdateInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__removeMotor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__setMotor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radius, terrainCircleSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Maps and Environment

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.isAttached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Maps and Environment

### vehicle_systems.components.terrain_circle_component.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Maps and Environment

### vehicle_systems.components.terrain_circle_component.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### vehicle_systems.components.terrain_circle_component.g_logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Maps and Environment

## Relationships

- vehicle_systems.components.terrain_circle_component - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_systems.components.terrain_circle_component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.CallbackDelayer.delayCallback (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.CallbackDelayer.destroy (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.CallbackDelayer.stopCallback (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component - **IMPORTS** -> math (Runtime module namespace reference)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.attach (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.configure (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__removeMotor (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.detach (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__getUpdateInterval (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__detachAreaVisualFromModel (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__setMotor (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__attachAreaVisualToModel (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__update (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.isAttached (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.isVisible (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.destroy (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.setVisible (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__create (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_systems.components.terrain_circle_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicle_systems.components.terrain_circle_component.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.set (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.flatDistTo (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_PROPERTY** -> vehicle_systems.components.terrain_circle_component.Vector2.y (Runtime property descriptor)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.tuple (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_PROPERTY** -> vehicle_systems.components.terrain_circle_component.Vector2.length (Runtime property descriptor)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.normalise (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_PROPERTY** -> vehicle_systems.components.terrain_circle_component.Vector2.lengthSquared (Runtime property descriptor)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.distSqrTo (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.distTo (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_PROPERTY** -> vehicle_systems.components.terrain_circle_component.Vector2.x (Runtime property descriptor)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.angle (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_PROPERTY** -> vehicle_systems.components.terrain_circle_component.Vector2.isReference (Runtime property descriptor)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.cross2D (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.getVector (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.scale (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.setVector (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.list (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.setPitchYaw (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.signedAngle (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.flatDistSqrTo (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 - **DECLARES_METHOD** -> vehicle_systems.components.terrain_circle_component.Vector2.dot (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component - **IMPORTS** -> Math (Runtime module namespace reference)