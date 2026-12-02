# comp7_light.gui.battle_control.arena_info.arena_descrs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_light.gui.battle_control.arena_info.arena_descrs
- **Objects:** 6
- **Updated:** 2026-12-02 10:58:37

## Objects

### comp7_light.gui.battle_control.arena_info.arena_descrs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/battle_control/arena_info/arena_descrs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ArenaDescriptionWithInvitation", 
    "Comp7LightBattlesDescription", 
    "R", 
    "absolute_import", 
    "backport"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isInvitationEnabled"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation.isInvitationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.arena_descrs.Comp7LightBattlesDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getBattleTypeIconPath"
  ], 
  "bases": [
    "gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.arena_descrs.Comp7LightBattlesDescription.getBattleTypeIconPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_descrs.Comp7LightBattlesDescription"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### comp7_light.gui.battle_control.arena_info.arena_descrs.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- comp7_light.gui.battle_control.arena_info.arena_descrs - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.battle_control.arena_info.arena_descrs.Comp7LightBattlesDescription - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation (Runtime class __bases__)
- comp7_light.gui.battle_control.arena_info.arena_descrs.Comp7LightBattlesDescription - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.arena_descrs.Comp7LightBattlesDescription.getBattleTypeIconPath (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation - **INHERITS** -> gui.battle_control.arena_info.arena_descrs.ArenaWithLabelDescription (Runtime class __bases__)
- comp7_light.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.arena_descrs.ArenaDescriptionWithInvitation.isInvitationEnabled (Runtime class dictionary)