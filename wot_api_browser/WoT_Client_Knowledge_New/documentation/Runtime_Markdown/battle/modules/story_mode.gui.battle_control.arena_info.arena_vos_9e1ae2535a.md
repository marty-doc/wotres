# story_mode.gui.battle_control.arena_info.arena_vos

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/story_mode.gui.battle_control.arena_info.arena_vos
- **Objects:** 3
- **Updated:** 2026-12-02 11:22:52

## Objects

### story_mode.gui.battle_control.arena_info.arena_vos

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/battle_control/arena_info/arena_vos.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "VEHICLE_BUNKER_TURRET_TAG", 
    "absolute_import", 
    "getDisplayedClassTag", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.arena_info.arena_vos.VEHICLE_BUNKER_TURRET_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

bunkerTurret

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Turrets and Guns

### story_mode.gui.battle_control.arena_info.arena_vos.getDisplayedClassTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, defaultClassTag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.battle_control.arena_info.arena_vos - **IMPORTS** -> typing (Runtime module namespace reference)