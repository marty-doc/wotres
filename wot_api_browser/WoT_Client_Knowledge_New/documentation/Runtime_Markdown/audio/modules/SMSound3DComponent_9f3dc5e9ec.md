# SMSound3DComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/SMSound3DComponent
- **Objects:** 14
- **Updated:** 2026-12-02 10:57:03

## Objects

### SMSound3DComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/SMSound3DComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "SMSound3DComponent", 
    "SMSound3DObjectComponent", 
    "SMSoundAbstractComponent", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DComponent.SMSound3DComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_play", 
    "soundObject"
  ], 
  "bases": [
    "SMSoundAbstractComponent.SMSoundAbstractComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DComponent.SMSound3DComponent._play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DComponent.SMSound3DComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DComponent.SMSound3DComponent.soundObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DComponent.SMSound3DComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DComponent.SMSound3DObjectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SOUND_OBJ_NAME_PATTERN", 
    "onDestroy", 
    "soundObject"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DComponent.SMSound3DObjectComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DComponent.SMSound3DObjectComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### SMSound3DComponent.SMSound3DObjectComponent.soundObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DComponent.SMSound3DObjectComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DComponent.SMSoundAbstractComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_isPlayerVehicle", 
    "_needToPlay", 
    "_onAvatarReady", 
    "_play", 
    "_playSound", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DComponent.SMSoundAbstractComponent._isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DComponent.SMSoundAbstractComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SMSound3DComponent.SMSoundAbstractComponent._needToPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DComponent.SMSoundAbstractComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DComponent.SMSoundAbstractComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DComponent.SMSoundAbstractComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DComponent.SMSoundAbstractComponent._play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DComponent.SMSoundAbstractComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DComponent.SMSoundAbstractComponent._playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playTo, soundName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DComponent.SMSoundAbstractComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DComponent.SMSoundAbstractComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DComponent.SMSoundAbstractComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- SMSound3DComponent.SMSoundAbstractComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMSound3DComponent.SMSoundAbstractComponent - **DECLARES_METHOD** -> SMSound3DComponent.SMSoundAbstractComponent._playSound (Runtime class dictionary)
- SMSound3DComponent.SMSoundAbstractComponent - **DECLARES_METHOD** -> SMSound3DComponent.SMSoundAbstractComponent._onAvatarReady (Runtime class dictionary)
- SMSound3DComponent.SMSoundAbstractComponent - **DECLARES_METHOD** -> SMSound3DComponent.SMSoundAbstractComponent._isPlayerVehicle (Runtime class dictionary)
- SMSound3DComponent.SMSoundAbstractComponent - **DECLARES_METHOD** -> SMSound3DComponent.SMSoundAbstractComponent._needToPlay (Runtime class dictionary)
- SMSound3DComponent.SMSoundAbstractComponent - **DECLARES_METHOD** -> SMSound3DComponent.SMSoundAbstractComponent.onDestroy (Runtime class dictionary)
- SMSound3DComponent.SMSoundAbstractComponent - **DECLARES_METHOD** -> SMSound3DComponent.SMSoundAbstractComponent._play (Runtime class dictionary)
- SMSound3DComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- SMSound3DComponent.SMSound3DComponent - **INHERITS** -> SMSoundAbstractComponent.SMSoundAbstractComponent (Runtime class __bases__)
- SMSound3DComponent.SMSound3DComponent - **DECLARES_METHOD** -> SMSound3DComponent.SMSound3DComponent._play (Runtime class dictionary)
- SMSound3DComponent.SMSound3DComponent - **DECLARES_PROPERTY** -> SMSound3DComponent.SMSound3DComponent.soundObject (Runtime property descriptor)
- SMSound3DComponent.SMSound3DObjectComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMSound3DComponent.SMSound3DObjectComponent - **DECLARES_METHOD** -> SMSound3DComponent.SMSound3DObjectComponent.onDestroy (Runtime class dictionary)
- SMSound3DComponent.SMSound3DObjectComponent - **DECLARES_PROPERTY** -> SMSound3DComponent.SMSound3DObjectComponent.soundObject (Runtime property descriptor)