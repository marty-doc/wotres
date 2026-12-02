# story_mode.gui.battle_control.arena_descr

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/story_mode.gui.battle_control.arena_descr
- **Objects:** 6
- **Updated:** 2026-12-02 11:22:52

## Objects

### story_mode.gui.battle_control.arena_descr

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/battle_control/arena_descr.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ArenaDescription", 
    "ArenaWithLabelDescription", 
    "absolute_import", 
    "settings"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.arena_descr.ArenaDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getScreenIcon"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.arena_descr.ArenaDescription.getScreenIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.arena_descr.ArenaDescription"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFrameLabel", 
    "getLegacyFrameLabel"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription.getFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription.getLegacyFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription (Runtime class __bases__)
- story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription - **DECLARES_METHOD** -> story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription.getLegacyFrameLabel (Runtime class dictionary)
- story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription - **DECLARES_METHOD** -> story_mode.gui.battle_control.arena_descr.ArenaWithLabelDescription.getFrameLabel (Runtime class dictionary)
- story_mode.gui.battle_control.arena_descr.ArenaDescription - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- story_mode.gui.battle_control.arena_descr.ArenaDescription - **DECLARES_METHOD** -> story_mode.gui.battle_control.arena_descr.ArenaDescription.getScreenIcon (Runtime class dictionary)
- story_mode.gui.battle_control.arena_descr - **IMPORTS** -> gui.battle_control.arena_info.settings (Runtime module namespace reference)