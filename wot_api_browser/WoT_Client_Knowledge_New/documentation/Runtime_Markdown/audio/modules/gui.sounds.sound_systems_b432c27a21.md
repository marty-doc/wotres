# gui.sounds.sound_systems

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.sounds.sound_systems
- **Objects:** 2
- **Updated:** 2026-12-02 11:17:38

## Objects

### gui.sounds.sound_systems

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/sounds/sound_systems/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "WWISE", 
    "getCurrentSoundSystem", 
    "no_system", 
    "wwise_system"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.getCurrentSoundSystem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.sounds.sound_systems - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.sounds.sound_systems - **IMPORTS** -> gui.sounds.sound_systems.wwise_system (Runtime module namespace reference)
- gui.sounds.sound_systems - **IMPORTS** -> gui.sounds.sound_systems.no_system (Runtime module namespace reference)