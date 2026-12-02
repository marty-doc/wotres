# AimSound

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/AimSound
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:35

## Objects

### AimSound

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AimSound.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AimSound", 
    "SoundGroups", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### AimSound.AimSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "TARGET_LOCKED", 
    "TARGET_LOST", 
    "TARGET_UNLOCKED", 
    "aimSounds", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### AimSound.AimSound.play

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AimSound.AimSound"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- AimSound.AimSound - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AimSound.AimSound - **DECLARES_METHOD** -> AimSound.AimSound.play (Runtime class dictionary)
- AimSound - **IMPORTS** -> SoundGroups (Runtime module namespace reference)