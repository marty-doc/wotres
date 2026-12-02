# battleground.loot_drop_object

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.loot_drop_object
- **Objects:** 162
- **Updated:** 2026-12-02 10:57:50

## Objects

### battleground.loot_drop_object

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/loot_drop_object.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "BomberDesc", 
    "CGF", 
    "CallbackDelayer", 
    "Component", 
    "ComponentController", 
    "ComponentDescriptor", 
    "ComponentDescriptorTyped", 
    "CompoundBomber", 
    "CurveControlPoint", 
    "DescendSimulator", 
    "DropPlane", 
    "Easing", 
    "Event", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "ISelfAssembler", 
    "Loader", 
    "Math", 
    "ModelComponent", 
    "ParachuteCargo", 
    "PlaneLootAirdrop", 
    "PlaneLootAirdropSystem", 
    "SequenceComponent", 
    "absolute_import", 
    "dependency", 
    "division", 
    "loadComponentSystem", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "random"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.BomberDesc

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BomberDesc(modelName, soundEvent, initPointA, initPointB, flyAnimation)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flyAnimation", 
    "initPointA", 
    "initPointB", 
    "modelName", 
    "soundEvent"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Sound and Audio, Animation, Battle Modes and Scenarios, Equipment and Consumables

### battleground.loot_drop_object.BomberDesc._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.BomberDesc._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BomberDesc object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.BomberDesc._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BomberDesc object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.BomberDesc.flyAnimation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.loot_drop_object.BomberDesc.initPointA

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.BomberDesc.initPointB

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.BomberDesc.modelName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battleground.loot_drop_object.BomberDesc.soundEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.BomberDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### battleground.loot_drop_object.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.loot_drop_object.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.loot_drop_object.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.loot_drop_object.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.loot_drop_object.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### battleground.loot_drop_object.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.loot_drop_object.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.loot_drop_object.Component

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.Component.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.Component.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.Component"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.Component.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.Component"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ComponentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activate", 
    "addComponent", 
    "deactivate", 
    "destroy", 
    "registerComponent", 
    "removeComponent", 
    "reset", 
    "touchDescriptor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ComponentController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ComponentController.addComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ComponentController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ComponentController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ComponentController"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ComponentController.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ComponentController.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ComponentController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ComponentController.touchDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptorName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ComponentController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### battleground.loot_drop_object.ComponentDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ComponentDescriptor__isIterable", 
    "_ComponentDescriptor__setValue"
  ], 
  "bases": [
    "components_base.auto_properties.AutoProperty"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### battleground.loot_drop_object.ComponentDescriptor._ComponentDescriptor__isIterable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ComponentDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### battleground.loot_drop_object.ComponentDescriptor._ComponentDescriptor__setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, instance, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ComponentDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### battleground.loot_drop_object.ComponentDescriptorTyped

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "components_base.component_descriptor.ComponentDescriptor"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### battleground.loot_drop_object.CompoundBomber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CompoundBomber__onFlightStarted", 
    "_loadRes", 
    "_onAttackEnded", 
    "_onModelLoaded", 
    "destroy", 
    "setTrigger", 
    "tick"
  ], 
  "bases": [
    "BombersWing.Bomber"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.CompoundBomber._CompoundBomber__onFlightStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CompoundBomber"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.CompoundBomber._loadRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CompoundBomber"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.CompoundBomber._onAttackEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, velocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CompoundBomber"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.CompoundBomber._onModelLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CompoundBomber"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battleground.loot_drop_object.CompoundBomber.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CompoundBomber"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.loot_drop_object.CompoundBomber.setTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CompoundBomber"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.CompoundBomber.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentTime, timeDelta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CompoundBomber"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### battleground.loot_drop_object.CurveControlPoint

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CurveControlPoint(position, direction, time)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "direction", 
    "position", 
    "time"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.CurveControlPoint._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CurveControlPoint"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.CurveControlPoint._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurveControlPoint object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CurveControlPoint"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.CurveControlPoint._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurveControlPoint object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.CurveControlPoint"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.CurveControlPoint.direction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.CurveControlPoint"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.CurveControlPoint.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.CurveControlPoint"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.CurveControlPoint.time

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.CurveControlPoint"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.DescendSimulator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "matrix", 
    "tick"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.DescendSimulator.matrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.DescendSimulator"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.DescendSimulator.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.DescendSimulator"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### battleground.loot_drop_object.DropPlane

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ARRIVAL_TRAJECTORY_INCLINATION", 
    "ARRIVAL_VECTOR", 
    "CLOSE_CARGO_ANIMATION_TRIGGER", 
    "DEPARTURE_TRAJECTORY_INCLINATION", 
    "DEPARTURE_VECTOR", 
    "FLIGHT_SPEED", 
    "FLY_TIME_AFTER_DROP", 
    "FLY_TIME_BEFORE_DROP", 
    "OPEN_CARGO_ANIMATION_TRIGGER", 
    "TimingConfig", 
    "UNLOAD_ANIMATION_TIME", 
    "_DropPlane__closeCargo", 
    "_DropPlane__dynamicObjectsCache", 
    "_DropPlane__openCargo", 
    "_DropPlane__sessionProvider", 
    "activate", 
    "deactivate", 
    "destroy", 
    "flightYaw", 
    "tick"
  ], 
  "bases": [
    "components_base.component.Component", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.DropPlane.TimingConfig

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

TimingConfig(flightStartTime, deliveryTime, flightEndTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.DropPlane"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.loot_drop_object.DropPlane._DropPlane__closeCargo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.DropPlane"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.DropPlane._DropPlane__openCargo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.DropPlane"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.DropPlane.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.DropPlane"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.DropPlane.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.DropPlane"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.DropPlane.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.DropPlane"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.loot_drop_object.DropPlane.flightYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.DropPlane"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.DropPlane.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.DropPlane"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### battleground.loot_drop_object.Easing

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "a", 
    "b", 
    "exponentialEasing", 
    "linearEasing", 
    "reset", 
    "squareEasing", 
    "squareEasingInOut", 
    "stopped", 
    "t", 
    "update", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Easing.a

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.Easing"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Easing.b

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.Easing"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Easing.exponentialEasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (start, end, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.Easing"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Easing.linearEasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (a, b, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.Easing"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Easing.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.Easing"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Easing.squareEasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (a, b, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.Easing"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Easing.squareEasingInOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (start, end, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.Easing"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Easing.stopped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.Easing"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Easing.t

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.Easing"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Easing.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.Easing"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Easing.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.Easing"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### battleground.loot_drop_object.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### battleground.loot_drop_object.IBattleDynamicObjectsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.loot_drop_object.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.loot_drop_object.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.loot_drop_object.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### battleground.loot_drop_object.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### battleground.loot_drop_object.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battleground.loot_drop_object.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### battleground.loot_drop_object.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.loot_drop_object.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### battleground.loot_drop_object.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.loot_drop_object.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.loot_drop_object.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.loot_drop_object.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### battleground.loot_drop_object.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.loot_drop_object.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.loot_drop_object.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### battleground.loot_drop_object.ISelfAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "assembleOnLoad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.ISelfAssembler.assembleOnLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ISelfAssembler"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.Loader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battleground.loot_drop_object.ModelComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "activate", 
    "attach", 
    "compoundModel", 
    "deactivate", 
    "detach", 
    "position", 
    "setMotor", 
    "setPosition"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ModelComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ModelComponent.attach

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ModelComponent.compoundModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ModelComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ModelComponent.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attachment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ModelComponent.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ModelComponent.setMotor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ModelComponent.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ModelComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.ParachuteCargo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "LANDING_ANIMATION_TRIGGER_OFFSET", 
    "LANDING_TRIGGER", 
    "_ParachuteCargo__animateLanding", 
    "activate", 
    "deactivate", 
    "descendSimulator", 
    "destroy", 
    "landingAnimation", 
    "model", 
    "tick"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.ParachuteCargo._ParachuteCargo__animateLanding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ParachuteCargo"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.ParachuteCargo.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ParachuteCargo"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.ParachuteCargo.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ParachuteCargo"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.ParachuteCargo.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ParachuteCargo"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.loot_drop_object.ParachuteCargo.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.ParachuteCargo"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### battleground.loot_drop_object.PlaneLootAirdrop

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DESCEND_TIME", 
    "DROP_ALTITUDE", 
    "FLY_TIME_AFTER_DROP", 
    "FLY_TIME_BEFORE_DROP", 
    "POST_DELIVERY_CARGO_LIFETIME", 
    "_PlaneLootAirdrop__dropCrate", 
    "_PlaneLootAirdrop__dynamicObjectsCache", 
    "_PlaneLootAirdrop__killCargo", 
    "_PlaneLootAirdrop__launchPlane", 
    "_PlaneLootAirdrop__onCargoLoad", 
    "_PlaneLootAirdrop__processFlightEnd", 
    "_PlaneLootAirdrop__sessionProvider", 
    "destroy", 
    "domain", 
    "start"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "battleground.iself_assembler.ISelfAssembler"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__dropCrate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__killCargo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__launchPlane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__onCargoLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cargo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__processFlightEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battleground.loot_drop_object.PlaneLootAirdrop.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.loot_drop_object.PlaneLootAirdrop.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.loot_drop_object.PlaneLootAirdropSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DropPlaneIterate", 
    "ParachuteCargoActivate", 
    "ParachuteCargoDeactivate", 
    "ParachuteCargoIterate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battleground.loot_drop_object.PlaneLootAirdropSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.PlaneLootAirdropSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battleground.loot_drop_object.SequenceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SequenceComponent__startUnchecked", 
    "_SequenceComponent__stopUnchecked", 
    "bindAsTerrainEffect", 
    "bindToCompound", 
    "bindToModel", 
    "createTerrainEffect", 
    "deactivate", 
    "destroy", 
    "disable", 
    "enable", 
    "sequenceAnimator", 
    "setTrigger", 
    "start", 
    "stop", 
    "unbind"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent._SequenceComponent__startUnchecked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent._SequenceComponent__stopUnchecked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.bindAsTerrainEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.bindToCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.bindToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, spaceId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.createTerrainEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.sequenceAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.setTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.SequenceComponent.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.loot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.loot_drop_object.loadComponentSystem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### battleground.loot_drop_object.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battleground.loot_drop_object.ComponentController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.ComponentController - **DECLARES_METHOD** -> battleground.loot_drop_object.ComponentController.reset (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController - **DECLARES_METHOD** -> battleground.loot_drop_object.ComponentController.activate (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController - **DECLARES_METHOD** -> battleground.loot_drop_object.ComponentController.addComponent (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController - **DECLARES_METHOD** -> battleground.loot_drop_object.ComponentController.deactivate (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController - **DECLARES_METHOD** -> battleground.loot_drop_object.ComponentController.registerComponent (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController - **DECLARES_METHOD** -> battleground.loot_drop_object.ComponentController.removeComponent (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController - **DECLARES_METHOD** -> battleground.loot_drop_object.ComponentController.destroy (Runtime class dictionary)
- battleground.loot_drop_object.ComponentController - **DECLARES_METHOD** -> battleground.loot_drop_object.ComponentController.touchDescriptor (Runtime class dictionary)
- battleground.loot_drop_object.ParachuteCargo - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.loot_drop_object.ParachuteCargo - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.loot_drop_object.ParachuteCargo - **DECLARES_METHOD** -> battleground.loot_drop_object.ParachuteCargo.activate (Runtime class dictionary)
- battleground.loot_drop_object.ParachuteCargo - **DECLARES_METHOD** -> battleground.loot_drop_object.ParachuteCargo.deactivate (Runtime class dictionary)
- battleground.loot_drop_object.ParachuteCargo - **DECLARES_METHOD** -> battleground.loot_drop_object.ParachuteCargo.tick (Runtime class dictionary)
- battleground.loot_drop_object.ParachuteCargo - **DECLARES_METHOD** -> battleground.loot_drop_object.ParachuteCargo.destroy (Runtime class dictionary)
- battleground.loot_drop_object.ParachuteCargo - **DECLARES_METHOD** -> battleground.loot_drop_object.ParachuteCargo._ParachuteCargo__animateLanding (Runtime class dictionary)
- battleground.loot_drop_object - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battleground.loot_drop_object.ComponentDescriptor - **INHERITS** -> components_base.auto_properties.AutoProperty (Runtime class __bases__)
- battleground.loot_drop_object.ComponentDescriptor - **DECLARES_METHOD** -> battleground.loot_drop_object.ComponentDescriptor._ComponentDescriptor__isIterable (Runtime class dictionary)
- battleground.loot_drop_object.ComponentDescriptor - **DECLARES_METHOD** -> battleground.loot_drop_object.ComponentDescriptor._ComponentDescriptor__setValue (Runtime class dictionary)
- battleground.loot_drop_object - **IMPORTS** -> random (Runtime module namespace reference)
- battleground.loot_drop_object.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battleground.loot_drop_object.CallbackDelayer - **DECLARES_METHOD** -> battleground.loot_drop_object.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battleground.loot_drop_object.CallbackDelayer - **DECLARES_METHOD** -> battleground.loot_drop_object.CallbackDelayer.delayCallback (Runtime class dictionary)
- battleground.loot_drop_object.CallbackDelayer - **DECLARES_METHOD** -> battleground.loot_drop_object.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battleground.loot_drop_object.CallbackDelayer - **DECLARES_METHOD** -> battleground.loot_drop_object.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battleground.loot_drop_object.CallbackDelayer - **DECLARES_METHOD** -> battleground.loot_drop_object.CallbackDelayer.destroy (Runtime class dictionary)
- battleground.loot_drop_object.CallbackDelayer - **DECLARES_METHOD** -> battleground.loot_drop_object.CallbackDelayer.stopCallback (Runtime class dictionary)
- battleground.loot_drop_object - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- battleground.loot_drop_object.DropPlane - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- battleground.loot_drop_object.DropPlane - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.loot_drop_object.DropPlane - **DECLARES_METHOD** -> battleground.loot_drop_object.DropPlane.activate (Runtime class dictionary)
- battleground.loot_drop_object.DropPlane - **DECLARES_METHOD** -> battleground.loot_drop_object.DropPlane._DropPlane__openCargo (Runtime class dictionary)
- battleground.loot_drop_object.DropPlane - **DECLARES_PROPERTY** -> battleground.loot_drop_object.DropPlane.flightYaw (Runtime property descriptor)
- battleground.loot_drop_object.DropPlane - **DECLARES_METHOD** -> battleground.loot_drop_object.DropPlane._DropPlane__closeCargo (Runtime class dictionary)
- battleground.loot_drop_object.DropPlane - **DECLARES_METHOD** -> battleground.loot_drop_object.DropPlane.TimingConfig (Runtime class dictionary)
- battleground.loot_drop_object.DropPlane - **DECLARES_METHOD** -> battleground.loot_drop_object.DropPlane.tick (Runtime class dictionary)
- battleground.loot_drop_object.DropPlane - **DECLARES_METHOD** -> battleground.loot_drop_object.DropPlane.deactivate (Runtime class dictionary)
- battleground.loot_drop_object.DropPlane - **DECLARES_METHOD** -> battleground.loot_drop_object.DropPlane.destroy (Runtime class dictionary)
- battleground.loot_drop_object.CurveControlPoint - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battleground.loot_drop_object.CurveControlPoint - **DECLARES_METHOD** -> battleground.loot_drop_object.CurveControlPoint._make (Runtime class dictionary)
- battleground.loot_drop_object.CurveControlPoint - **DECLARES_PROPERTY** -> battleground.loot_drop_object.CurveControlPoint.direction (Runtime property descriptor)
- battleground.loot_drop_object.CurveControlPoint - **DECLARES_METHOD** -> battleground.loot_drop_object.CurveControlPoint._replace (Runtime class dictionary)
- battleground.loot_drop_object.CurveControlPoint - **DECLARES_METHOD** -> battleground.loot_drop_object.CurveControlPoint._asdict (Runtime class dictionary)
- battleground.loot_drop_object.CurveControlPoint - **DECLARES_PROPERTY** -> battleground.loot_drop_object.CurveControlPoint.time (Runtime property descriptor)
- battleground.loot_drop_object.CurveControlPoint - **DECLARES_PROPERTY** -> battleground.loot_drop_object.CurveControlPoint.position (Runtime property descriptor)
- battleground.loot_drop_object.Easing - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.Easing - **DECLARES_PROPERTY** -> battleground.loot_drop_object.Easing.a (Runtime property descriptor)
- battleground.loot_drop_object.Easing - **DECLARES_METHOD** -> battleground.loot_drop_object.Easing.linearEasing (Runtime class dictionary)
- battleground.loot_drop_object.Easing - **DECLARES_PROPERTY** -> battleground.loot_drop_object.Easing.b (Runtime property descriptor)
- battleground.loot_drop_object.Easing - **DECLARES_METHOD** -> battleground.loot_drop_object.Easing.exponentialEasing (Runtime class dictionary)
- battleground.loot_drop_object.Easing - **DECLARES_METHOD** -> battleground.loot_drop_object.Easing.update (Runtime class dictionary)
- battleground.loot_drop_object.Easing - **DECLARES_PROPERTY** -> battleground.loot_drop_object.Easing.value (Runtime property descriptor)
- battleground.loot_drop_object.Easing - **DECLARES_METHOD** -> battleground.loot_drop_object.Easing.reset (Runtime class dictionary)
- battleground.loot_drop_object.Easing - **DECLARES_METHOD** -> battleground.loot_drop_object.Easing.squareEasing (Runtime class dictionary)
- battleground.loot_drop_object.Easing - **DECLARES_METHOD** -> battleground.loot_drop_object.Easing.squareEasingInOut (Runtime class dictionary)
- battleground.loot_drop_object.Easing - **DECLARES_PROPERTY** -> battleground.loot_drop_object.Easing.stopped (Runtime property descriptor)
- battleground.loot_drop_object.Easing - **DECLARES_PROPERTY** -> battleground.loot_drop_object.Easing.t (Runtime property descriptor)
- battleground.loot_drop_object - **IMPORTS** -> Math (Runtime module namespace reference)
- battleground.loot_drop_object.DescendSimulator - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- battleground.loot_drop_object.DescendSimulator - **DECLARES_PROPERTY** -> battleground.loot_drop_object.DescendSimulator.matrix (Runtime property descriptor)
- battleground.loot_drop_object.DescendSimulator - **DECLARES_METHOD** -> battleground.loot_drop_object.DescendSimulator.tick (Runtime class dictionary)
- battleground.loot_drop_object.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battleground.loot_drop_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battleground.loot_drop_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battleground.loot_drop_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battleground.loot_drop_object - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battleground.loot_drop_object.Component - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.Component - **DECLARES_METHOD** -> battleground.loot_drop_object.Component.activate (Runtime class dictionary)
- battleground.loot_drop_object.Component - **DECLARES_METHOD** -> battleground.loot_drop_object.Component.deactivate (Runtime class dictionary)
- battleground.loot_drop_object.Component - **DECLARES_METHOD** -> battleground.loot_drop_object.Component.destroy (Runtime class dictionary)
- battleground.loot_drop_object.ISelfAssembler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.ISelfAssembler - **DECLARES_METHOD** -> battleground.loot_drop_object.ISelfAssembler.assembleOnLoad (Runtime class dictionary)
- battleground.loot_drop_object - **IMPORTS** -> math_utils (Runtime module namespace reference)
- battleground.loot_drop_object.Loader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.PlaneLootAirdrop - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.loot_drop_object.PlaneLootAirdrop - **INHERITS** -> battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.loot_drop_object.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__dropCrate (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__launchPlane (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__killCargo (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__processFlightEnd (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.loot_drop_object.PlaneLootAirdrop.start (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.loot_drop_object.PlaneLootAirdrop.destroy (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.loot_drop_object.PlaneLootAirdrop._PlaneLootAirdrop__onCargoLoad (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber - **INHERITS** -> BombersWing.Bomber (Runtime class __bases__)
- battleground.loot_drop_object.CompoundBomber - **DECLARES_METHOD** -> battleground.loot_drop_object.CompoundBomber._CompoundBomber__onFlightStarted (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber - **DECLARES_METHOD** -> battleground.loot_drop_object.CompoundBomber._onModelLoaded (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber - **DECLARES_METHOD** -> battleground.loot_drop_object.CompoundBomber._onAttackEnded (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber - **DECLARES_METHOD** -> battleground.loot_drop_object.CompoundBomber.destroy (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber - **DECLARES_METHOD** -> battleground.loot_drop_object.CompoundBomber.tick (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber - **DECLARES_METHOD** -> battleground.loot_drop_object.CompoundBomber.setTrigger (Runtime class dictionary)
- battleground.loot_drop_object.CompoundBomber - **DECLARES_METHOD** -> battleground.loot_drop_object.CompoundBomber._loadRes (Runtime class dictionary)
- battleground.loot_drop_object.ComponentDescriptorTyped - **INHERITS** -> components_base.component_descriptor.ComponentDescriptor (Runtime class __bases__)
- battleground.loot_drop_object - **IMPORTS** -> CGF (Runtime module namespace reference)
- battleground.loot_drop_object.ModelComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- battleground.loot_drop_object.ModelComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.ModelComponent.activate (Runtime class dictionary)
- battleground.loot_drop_object.ModelComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.ModelComponent.deactivate (Runtime class dictionary)
- battleground.loot_drop_object.ModelComponent - **DECLARES_PROPERTY** -> battleground.loot_drop_object.ModelComponent.compoundModel (Runtime property descriptor)
- battleground.loot_drop_object.ModelComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.ModelComponent.attach (Runtime class dictionary)
- battleground.loot_drop_object.ModelComponent - **DECLARES_PROPERTY** -> battleground.loot_drop_object.ModelComponent.position (Runtime property descriptor)
- battleground.loot_drop_object.ModelComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.ModelComponent.setPosition (Runtime class dictionary)
- battleground.loot_drop_object.ModelComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.ModelComponent.setMotor (Runtime class dictionary)
- battleground.loot_drop_object.ModelComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.ModelComponent.detach (Runtime class dictionary)
- battleground.loot_drop_object.PlaneLootAirdropSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battleground.loot_drop_object.PlaneLootAirdropSystem - **DECLARES_METHOD** -> battleground.loot_drop_object.PlaneLootAirdropSystem.update (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.loot_drop_object.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.loot_drop_object.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.loot_drop_object.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.loot_drop_object.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.loot_drop_object.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.loot_drop_object.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.loot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.loot_drop_object.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent._SequenceComponent__stopUnchecked (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent.enable (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent.bindAsTerrainEffect (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent._SequenceComponent__startUnchecked (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent.stop (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent.disable (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_PROPERTY** -> battleground.loot_drop_object.SequenceComponent.sequenceAnimator (Runtime property descriptor)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent.unbind (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent.deactivate (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent.bindToModel (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent.start (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent.bindToCompound (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent.setTrigger (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent.destroy (Runtime class dictionary)
- battleground.loot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.loot_drop_object.SequenceComponent.createTerrainEffect (Runtime class dictionary)
- battleground.loot_drop_object.BomberDesc - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battleground.loot_drop_object.BomberDesc - **DECLARES_METHOD** -> battleground.loot_drop_object.BomberDesc._make (Runtime class dictionary)
- battleground.loot_drop_object.BomberDesc - **DECLARES_METHOD** -> battleground.loot_drop_object.BomberDesc._replace (Runtime class dictionary)
- battleground.loot_drop_object.BomberDesc - **DECLARES_METHOD** -> battleground.loot_drop_object.BomberDesc._asdict (Runtime class dictionary)
- battleground.loot_drop_object.BomberDesc - **DECLARES_PROPERTY** -> battleground.loot_drop_object.BomberDesc.modelName (Runtime property descriptor)
- battleground.loot_drop_object.BomberDesc - **DECLARES_PROPERTY** -> battleground.loot_drop_object.BomberDesc.initPointB (Runtime property descriptor)
- battleground.loot_drop_object.BomberDesc - **DECLARES_PROPERTY** -> battleground.loot_drop_object.BomberDesc.initPointA (Runtime property descriptor)
- battleground.loot_drop_object.BomberDesc - **DECLARES_PROPERTY** -> battleground.loot_drop_object.BomberDesc.flyAnimation (Runtime property descriptor)
- battleground.loot_drop_object.BomberDesc - **DECLARES_PROPERTY** -> battleground.loot_drop_object.BomberDesc.soundEvent (Runtime property descriptor)
- battleground.loot_drop_object - **IMPORTS** -> math (Runtime module namespace reference)
- battleground.loot_drop_object.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- battleground.loot_drop_object.Event - **DECLARES_METHOD** -> battleground.loot_drop_object.Event.clear (Runtime class dictionary)