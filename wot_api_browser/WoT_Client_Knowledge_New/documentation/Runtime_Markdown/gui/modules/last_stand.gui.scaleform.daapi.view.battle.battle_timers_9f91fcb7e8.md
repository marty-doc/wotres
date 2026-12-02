# last_stand.gui.scaleform.daapi.view.battle.battle_timers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.battle_timers
- **Objects:** 13
- **Updated:** 2026-12-02 11:21:16

## Objects

### last_stand.gui.scaleform.daapi.view.battle.battle_timers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/battle_timers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "COUNTDOWN_STATE", 
    "PreBattleTimer", 
    "R", 
    "_HIDE_ALL_DELAY", 
    "absolute_import", 
    "backport", 
    "battle_timers"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.COUNTDOWN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "START", 
    "STOP", 
    "UNDEFINED", 
    "VISIBLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_clearHideAllCB", 
    "_dispose", 
    "_doHideAll", 
    "_getMessage", 
    "_getWinConditionText", 
    "_getWinMessage", 
    "_onHideAll", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._clearHideAllCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._doHideAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._getWinConditionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._getWinMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._onHideAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.battle_timers.R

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

**Additional Topics:** XML and Game Configuration

### last_stand.gui.scaleform.daapi.view.battle.battle_timers._HIDE_ALL_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Timers and Scheduling

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.battle_timers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.COUNTDOWN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.battle_timers (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.battle_timers.PreBattleTimer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._onHideAll (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer.updateBattleCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._doHideAll (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._getWinConditionText (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._getWinMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._getMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.battle_timers.PreBattleTimer._clearHideAllCB (Runtime class dictionary)