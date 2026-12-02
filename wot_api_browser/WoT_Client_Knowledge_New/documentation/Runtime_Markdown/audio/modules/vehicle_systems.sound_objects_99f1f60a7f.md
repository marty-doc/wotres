# vehicle_systems.sound_objects

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/vehicle_systems.sound_objects
- **Objects:** 9
- **Updated:** 2026-12-02 11:23:22

## Objects

### vehicle_systems.sound_objects

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/sound_objects.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "IS_EDITOR", 
    "SOUND_OBJECT_STUB", 
    "SoundObjectStub", 
    "TankSoundObjectsIndexes", 
    "absolute_import", 
    "getGunSoundObject", 
    "getGunSoundObjectDistance"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.sound_objects.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.sound_objects.SOUND_OBJECT_STUB

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "vehicle_systems.sound_objects.SoundObjectStub"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.sound_objects.SoundObjectStub

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "play", 
    "setRTPC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.sound_objects.SoundObjectStub.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.sound_objects.SoundObjectStub"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.sound_objects.SoundObjectStub.setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.sound_objects.SoundObjectStub"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.sound_objects.TankSoundObjectsIndexes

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

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.sound_objects.getGunSoundObject

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.sound_objects.getGunSoundObjectDistance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.sound_objects.TankSoundObjectsIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.sound_objects - **EXPOSES_RUNTIME_INSTANCE** -> vehicle_systems.sound_objects.SoundObjectStub (Instance found in module global namespace)
- vehicle_systems.sound_objects.SoundObjectStub - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.sound_objects.SoundObjectStub - **DECLARES_METHOD** -> vehicle_systems.sound_objects.SoundObjectStub.play (Runtime class dictionary)
- vehicle_systems.sound_objects.SoundObjectStub - **DECLARES_METHOD** -> vehicle_systems.sound_objects.SoundObjectStub.setRTPC (Runtime class dictionary)
- vehicle_systems.sound_objects - **IMPORTS** -> BigWorld (Runtime module namespace reference)