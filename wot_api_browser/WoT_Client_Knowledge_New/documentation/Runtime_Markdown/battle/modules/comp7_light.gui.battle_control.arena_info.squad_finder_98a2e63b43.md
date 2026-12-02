# comp7_light.gui.battle_control.arena_info.squad_finder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_light.gui.battle_control.arena_info.squad_finder
- **Objects:** 9
- **Updated:** 2026-12-02 10:58:37

## Objects

### comp7_light.gui.battle_control.arena_info.squad_finder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/battle_control/arena_info/squad_finder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Comp7LightTeamScopeNumberingFinder", 
    "TeamScopeNumberingFinder", 
    "absolute_import", 
    "lrange"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.squad_finder.Comp7LightTeamScopeNumberingFinder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getSquadRange"
  ], 
  "bases": [
    "gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.squad_finder.Comp7LightTeamScopeNumberingFinder._getSquadRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.squad_finder.Comp7LightTeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_teamsSquadIndices", 
    "clear", 
    "findSquadSizes", 
    "findSquads", 
    "getNumberOfSquads"
  ], 
  "bases": [
    "gui.battle_control.arena_info.squad_finder._SquadFinder"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.findSquadSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.findSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.getNumberOfSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.squad_finder.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder - **INHERITS** -> gui.battle_control.arena_info.squad_finder._SquadFinder (Runtime class __bases__)
- comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.getNumberOfSquads (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.findSquads (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.clear (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.findSquadSizes (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.squad_finder.Comp7LightTeamScopeNumberingFinder - **INHERITS** -> gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder (Runtime class __bases__)
- comp7_light.gui.battle_control.arena_info.squad_finder.Comp7LightTeamScopeNumberingFinder - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.squad_finder.Comp7LightTeamScopeNumberingFinder._getSquadRange (Runtime class dictionary)