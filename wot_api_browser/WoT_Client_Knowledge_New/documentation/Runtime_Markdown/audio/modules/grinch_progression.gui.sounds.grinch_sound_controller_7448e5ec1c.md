# grinch_progression.gui.sounds.grinch_sound_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/grinch_progression.gui.sounds.grinch_sound_controller
- **Objects:** 5
- **Updated:** 2026-12-02 11:00:39

## Objects

### grinch_progression.gui.sounds.grinch_sound_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/sounds/grinch_sound_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "GRINCH_SOUND_REMAPPING", 
    "GrinchSoundController", 
    "IGrinchSoundController", 
    "WWISE", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.sounds.grinch_sound_controller.GRINCH_SOUND_REMAPPING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinch_remapping

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.sounds.grinch_sound_controller.GrinchSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onAccountBecomePlayer"
  ], 
  "bases": [
    "grinch_progression.skeletons.grinch_sound_controller.IGrinchSoundController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.sounds.grinch_sound_controller.GrinchSoundController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.sounds.grinch_sound_controller.GrinchSoundController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch_progression.gui.sounds.grinch_sound_controller.IGrinchSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- grinch_progression.gui.sounds.grinch_sound_controller.GrinchSoundController - **INHERITS** -> grinch_progression.skeletons.grinch_sound_controller.IGrinchSoundController (Runtime class __bases__)
- grinch_progression.gui.sounds.grinch_sound_controller.GrinchSoundController - **DECLARES_METHOD** -> grinch_progression.gui.sounds.grinch_sound_controller.GrinchSoundController.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.gui.sounds.grinch_sound_controller.IGrinchSoundController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.sounds.grinch_sound_controller - **IMPORTS** -> WWISE (Runtime module namespace reference)