# grinch.cgf.rocket_acceleration

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.cgf.rocket_acceleration
- **Objects:** 18
- **Updated:** 2026-12-02 11:00:11

## Objects

### grinch.cgf.rocket_acceleration

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/rocket_acceleration.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "RocketAccelerationAbilityStateListener", 
    "SoundEvents", 
    "VSEComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.ComponentProperty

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

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.rocket_acceleration.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.rocket_acceleration.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.rocket_acceleration.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.rocket_acceleration.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.rocket_acceleration.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.RocketAccelerationAbilityStateListener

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

**Additional Topics:** Events and Handlers, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.SoundEvents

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

**Additional Topics:** Sound and Audio, Events and Handlers, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.VSEComponent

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

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.VSEComponent.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent"
}

**Additional Topics:** Entities and Components, User Interface, Localization and Text, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.VSEComponent.setInputParameter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent"
}

**Additional Topics:** Entities and Components, User Interface, Controls and Input, Localization and Text

### grinch.cgf.rocket_acceleration.VSEComponent.setOptionalInputParam

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent"
}

**Additional Topics:** Entities and Components, User Interface, Controls and Input, Localization and Text

### grinch.cgf.rocket_acceleration.VSEComponent.setVariables

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.VSEComponent.start

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

start(self: GenericComponents.VSEComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.VSEComponent.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: GenericComponents.VSEComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### grinch.cgf.rocket_acceleration.VSEComponent.triggerEvent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.rocket_acceleration.VSEComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Localization and Text

### grinch.cgf.rocket_acceleration.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

## Relationships

- grinch.cgf.rocket_acceleration - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch.cgf.rocket_acceleration.RocketAccelerationAbilityStateListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.rocket_acceleration.SoundEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.rocket_acceleration.VSEComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- grinch.cgf.rocket_acceleration.VSEComponent - **DECLARES_METHOD** -> grinch.cgf.rocket_acceleration.VSEComponent.start (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.VSEComponent - **DECLARES_METHOD** -> grinch.cgf.rocket_acceleration.VSEComponent.triggerEvent (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.VSEComponent - **DECLARES_PROPERTY** -> grinch.cgf.rocket_acceleration.VSEComponent.context (Runtime property descriptor)
- grinch.cgf.rocket_acceleration.VSEComponent - **DECLARES_METHOD** -> grinch.cgf.rocket_acceleration.VSEComponent.setInputParameter (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.VSEComponent - **DECLARES_METHOD** -> grinch.cgf.rocket_acceleration.VSEComponent.setOptionalInputParam (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.VSEComponent - **DECLARES_METHOD** -> grinch.cgf.rocket_acceleration.VSEComponent.stop (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.VSEComponent - **DECLARES_METHOD** -> grinch.cgf.rocket_acceleration.VSEComponent.setVariables (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.rocket_acceleration.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.rocket_acceleration.ComponentProperty.index (Runtime property descriptor)
- grinch.cgf.rocket_acceleration.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.rocket_acceleration.ComponentProperty.name (Runtime property descriptor)
- grinch.cgf.rocket_acceleration.ComponentProperty - **DECLARES_METHOD** -> grinch.cgf.rocket_acceleration.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch.cgf.rocket_acceleration.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.rocket_acceleration.ComponentProperty.ownerName (Runtime property descriptor)
- grinch.cgf.rocket_acceleration.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.rocket_acceleration.ComponentProperty.metadata (Runtime property descriptor)