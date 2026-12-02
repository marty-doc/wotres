# last_stand.gui.battle_control.arena_info.ls_squad_finder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.gui.battle_control.arena_info.ls_squad_finder
- **Objects:** 9
- **Updated:** 2026-12-02 11:20:25

## Objects

### last_stand.gui.battle_control.arena_info.ls_squad_finder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_control/arena_info/ls_squad_finder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LSTeamScopeNumberingFinder", 
    "TeamScopeNumberingFinder", 
    "absolute_import", 
    "lrange"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.ls_squad_finder.LSTeamScopeNumberingFinder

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

### last_stand.gui.battle_control.arena_info.ls_squad_finder.LSTeamScopeNumberingFinder._getSquadRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_squad_finder.LSTeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder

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

### last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.findSquadSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.findSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.getNumberOfSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.ls_squad_finder.lrange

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

- last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder - **INHERITS** -> gui.battle_control.arena_info.squad_finder._SquadFinder (Runtime class __bases__)
- last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.getNumberOfSquads (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.findSquads (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.clear (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.findSquadSizes (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_squad_finder.LSTeamScopeNumberingFinder - **INHERITS** -> gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder (Runtime class __bases__)
- last_stand.gui.battle_control.arena_info.ls_squad_finder.LSTeamScopeNumberingFinder - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.ls_squad_finder.LSTeamScopeNumberingFinder._getSquadRange (Runtime class dictionary)