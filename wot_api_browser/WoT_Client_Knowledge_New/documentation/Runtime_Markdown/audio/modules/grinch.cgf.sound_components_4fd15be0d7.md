# grinch.cgf.sound_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/grinch.cgf.sound_components
- **Objects:** 23
- **Updated:** 2026-12-02 11:00:12

## Objects

### grinch.cgf.sound_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/sound_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "ConditionalSound2D", 
    "ConditionalSound3D", 
    "SoundGroups", 
    "SoundNotification", 
    "TankSoundObjectsIndexes", 
    "VehicleSound", 
    "VehicleSoundComponent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "registerComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.cgf.sound_components.ComponentProperty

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

### grinch.cgf.sound_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.cgf.sound_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.cgf.sound_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.cgf.sound_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.sound_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.cgf.sound_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.sound_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.cgf.sound_components.ConditionalSound2D

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "conditions", 
    "editorTitle", 
    "onEnterSound", 
    "onExitSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.cgf.sound_components.ConditionalSound3D

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "conditions", 
    "editorTitle", 
    "onEnterSound", 
    "onExitSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.cgf.sound_components.SoundNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "conditions", 
    "editorTitle", 
    "isUnique", 
    "onEnterNotification", 
    "onExitNotification", 
    "onlyForPlayerVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### grinch.cgf.sound_components.TankSoundObjectsIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.cgf.sound_components.VehicleSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SOUND_OBJ_NAMES_TO_INDEXES", 
    "editorTitle", 
    "getSoundObjectIndex", 
    "onEnterSoundNPC", 
    "onExitSoundNPC", 
    "soundObjectName"
  ], 
  "bases": [
    "grinch.cgf.sound_components.ConditionalSound3D"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.cgf.sound_components.VehicleSound.getSoundObjectIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_components.VehicleSound"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.cgf.sound_components.VehicleSoundComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehicleSoundComponent__createSoundObject", 
    "_VehicleSoundComponent__destroySound", 
    "_VehicleSoundComponent__getSoundObjectName", 
    "deactivate", 
    "destroy", 
    "play", 
    "setRTPC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.cgf.sound_components.VehicleSoundComponent._VehicleSoundComponent__createSoundObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.cgf.sound_components.VehicleSoundComponent._VehicleSoundComponent__destroySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### grinch.cgf.sound_components.VehicleSoundComponent._VehicleSoundComponent__getSoundObjectName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.cgf.sound_components.VehicleSoundComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.cgf.sound_components.VehicleSoundComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### grinch.cgf.sound_components.VehicleSoundComponent.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.cgf.sound_components.VehicleSoundComponent.setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nameRTPC, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.cgf.sound_components._logger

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

### grinch.cgf.sound_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- grinch.cgf.sound_components.ConditionalSound2D - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components.ConditionalSound3D - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components.VehicleSoundComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components.VehicleSoundComponent - **DECLARES_METHOD** -> grinch.cgf.sound_components.VehicleSoundComponent.setRTPC (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent - **DECLARES_METHOD** -> grinch.cgf.sound_components.VehicleSoundComponent.deactivate (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent - **DECLARES_METHOD** -> grinch.cgf.sound_components.VehicleSoundComponent.play (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent - **DECLARES_METHOD** -> grinch.cgf.sound_components.VehicleSoundComponent._VehicleSoundComponent__destroySound (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent - **DECLARES_METHOD** -> grinch.cgf.sound_components.VehicleSoundComponent._VehicleSoundComponent__createSoundObject (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent - **DECLARES_METHOD** -> grinch.cgf.sound_components.VehicleSoundComponent._VehicleSoundComponent__getSoundObjectName (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent - **DECLARES_METHOD** -> grinch.cgf.sound_components.VehicleSoundComponent.destroy (Runtime class dictionary)
- grinch.cgf.sound_components - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.cgf.sound_components.TankSoundObjectsIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components.SoundNotification - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.cgf.sound_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.sound_components.ComponentProperty.index (Runtime property descriptor)
- grinch.cgf.sound_components.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.sound_components.ComponentProperty.name (Runtime property descriptor)
- grinch.cgf.sound_components.ComponentProperty - **DECLARES_METHOD** -> grinch.cgf.sound_components.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch.cgf.sound_components.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.sound_components.ComponentProperty.ownerName (Runtime property descriptor)
- grinch.cgf.sound_components.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.sound_components.ComponentProperty.metadata (Runtime property descriptor)
- grinch.cgf.sound_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch.cgf.sound_components.VehicleSound - **INHERITS** -> grinch.cgf.sound_components.ConditionalSound3D (Runtime class __bases__)
- grinch.cgf.sound_components.VehicleSound - **DECLARES_METHOD** -> grinch.cgf.sound_components.VehicleSound.getSoundObjectIndex (Runtime class dictionary)
- grinch.cgf.sound_components - **IMPORTS** -> SoundGroups (Runtime module namespace reference)