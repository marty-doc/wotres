# story_mode.gui.game_control.sounds_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/story_mode.gui.game_control.sounds_controller
- **Objects:** 17
- **Updated:** 2026-12-02 11:22:53

## Objects

### story_mode.gui.game_control.sounds_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/game_control/sounds_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "DefaultAmbience", 
    "DefaultMusic", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "SoundGroups", 
    "SoundsController", 
    "WWISE", 
    "absolute_import", 
    "enum", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.DefaultAmbience

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.DefaultAmbience._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.sounds_controller.DefaultAmbience"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.DefaultMusic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.DefaultMusic._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.sounds_controller.DefaultMusic"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.GAMEMODE_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_gamemode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.GAMEMODE_STATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_gamemode_story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.SoundsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SoundsController__startSound", 
    "_startAmbience", 
    "_startMusic", 
    "setStateIfProvided", 
    "startBattleMusic", 
    "startMusicAndAmbience", 
    "stopBattleMusic", 
    "stopMusicAndAmbience", 
    "stopSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.SoundsController._SoundsController__startSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSound, newSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.SoundsController._startAmbience

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ambience)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.SoundsController._startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, music)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.SoundsController.setStateIfProvided

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (group=, state=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.SoundsController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundSchema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.game_control.sounds_controller.SoundsController.startMusicAndAmbience

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundSchema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.SoundsController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundSchema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.game_control.sounds_controller.SoundsController.stopMusicAndAmbience

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.sounds_controller.SoundsController.stopSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.sounds_controller.SoundsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.game_control.sounds_controller.DefaultAmbience - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.game_control.sounds_controller.DefaultAmbience - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.game_control.sounds_controller.DefaultAmbience - **DECLARES_METHOD** -> story_mode.gui.game_control.sounds_controller.DefaultAmbience._member_type_ (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.DefaultMusic - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.game_control.sounds_controller.DefaultMusic - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.game_control.sounds_controller.DefaultMusic - **DECLARES_METHOD** -> story_mode.gui.game_control.sounds_controller.DefaultMusic._member_type_ (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller - **IMPORTS** -> WWISE (Runtime module namespace reference)
- story_mode.gui.game_control.sounds_controller - **IMPORTS** -> enum (Runtime module namespace reference)
- story_mode.gui.game_control.sounds_controller.SoundsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.sounds_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.sounds_controller.SoundsController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.sounds_controller.SoundsController.startMusicAndAmbience (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.sounds_controller.SoundsController._SoundsController__startSound (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.sounds_controller.SoundsController._startMusic (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.sounds_controller.SoundsController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.sounds_controller.SoundsController.stopMusicAndAmbience (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.sounds_controller.SoundsController.stopSound (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.sounds_controller.SoundsController._startAmbience (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.sounds_controller.SoundsController.setStateIfProvided (Runtime class dictionary)
- story_mode.gui.game_control.sounds_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.game_control.sounds_controller - **IMPORTS** -> SoundGroups (Runtime module namespace reference)