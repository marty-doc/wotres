# last_stand.gui.battle_control.arena_info.ls_arena_descrs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.gui.battle_control.arena_info.ls_arena_descrs
- **Objects:** 7
- **Updated:** 2026-12-02 11:20:25

## Objects

### last_stand.gui.battle_control.arena_info.ls_arena_descrs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_control/arena_info/ls_arena_descrs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ArenaWithLabelDescription", 
    "BattleReplay", 
    "LSArenaDescription", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription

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

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription.getFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription.getLegacyFrameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getArenaBonusType", 
    "isInvitationEnabled"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription.getArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription.isInvitationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.DefaultArenaGuiDescription (Runtime class __bases__)
- last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription.getLegacyFrameLabel (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.ls_arena_descrs.ArenaWithLabelDescription.getFrameLabel (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription.getArenaBonusType (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.ls_arena_descrs.LSArenaDescription.isInvitationEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_arena_descrs - **IMPORTS** -> BattleReplay (Runtime module namespace reference)