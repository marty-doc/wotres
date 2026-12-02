# skeletons.gui.sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.sounds
- **Objects:** 19
- **Updated:** 2026-12-02 11:22:48

## Objects

### skeletons.gui.sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/sounds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IBattleController", 
    "IShotsResultSoundController", 
    "ISoundsController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### skeletons.gui.sounds.IBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### skeletons.gui.sounds.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.IBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### skeletons.gui.sounds.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.IBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### skeletons.gui.sounds.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.IBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### skeletons.gui.sounds.IShotsResultSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getBestShotResultSound", 
    "getBestSoundEventName", 
    "getVehicleHitResultSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.sounds.IShotsResultSoundController.getBestShotResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currBest, newSoundName, otherData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.IShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, Equipment and Consumables

### skeletons.gui.sounds.IShotsResultSoundController.getBestSoundEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bestSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.IShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.sounds.IShotsResultSoundController.getVehicleHitResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.IShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.sounds.ISoundsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "disable", 
    "enable", 
    "fini", 
    "init", 
    "isEnabled", 
    "setEnvForSpace", 
    "start", 
    "stop", 
    "system"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.sounds.ISoundsController.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.sounds.ISoundsController.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.sounds.ISoundsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.sounds.ISoundsController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.sounds.ISoundsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.sounds.ISoundsController.setEnvForSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID, newEnv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.sounds.ISoundsController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.sounds.ISoundsController.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.sounds.ISoundsController.system

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.sounds.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- skeletons.gui.sounds.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.sounds.IBattleController - **DECLARES_METHOD** -> skeletons.gui.sounds.IBattleController.getControllerID (Runtime class dictionary)
- skeletons.gui.sounds.IBattleController - **DECLARES_METHOD** -> skeletons.gui.sounds.IBattleController.startControl (Runtime class dictionary)
- skeletons.gui.sounds.IBattleController - **DECLARES_METHOD** -> skeletons.gui.sounds.IBattleController.stopControl (Runtime class dictionary)
- skeletons.gui.sounds - **IMPORTS** -> typing (Runtime module namespace reference)
- skeletons.gui.sounds.IShotsResultSoundController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- skeletons.gui.sounds.IShotsResultSoundController - **DECLARES_METHOD** -> skeletons.gui.sounds.IShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- skeletons.gui.sounds.IShotsResultSoundController - **DECLARES_METHOD** -> skeletons.gui.sounds.IShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- skeletons.gui.sounds.IShotsResultSoundController - **DECLARES_METHOD** -> skeletons.gui.sounds.IShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.sounds.ISoundsController - **DECLARES_METHOD** -> skeletons.gui.sounds.ISoundsController.setEnvForSpace (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController - **DECLARES_METHOD** -> skeletons.gui.sounds.ISoundsController.enable (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController - **DECLARES_METHOD** -> skeletons.gui.sounds.ISoundsController.isEnabled (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController - **DECLARES_METHOD** -> skeletons.gui.sounds.ISoundsController.stop (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController - **DECLARES_PROPERTY** -> skeletons.gui.sounds.ISoundsController.system (Runtime property descriptor)
- skeletons.gui.sounds.ISoundsController - **DECLARES_METHOD** -> skeletons.gui.sounds.ISoundsController.fini (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController - **DECLARES_METHOD** -> skeletons.gui.sounds.ISoundsController.start (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController - **DECLARES_METHOD** -> skeletons.gui.sounds.ISoundsController.init (Runtime class dictionary)
- skeletons.gui.sounds.ISoundsController - **DECLARES_METHOD** -> skeletons.gui.sounds.ISoundsController.disable (Runtime class dictionary)