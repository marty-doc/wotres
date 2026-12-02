# frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer
- **Objects:** 22
- **Updated:** 2026-12-02 10:59:03

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_pre_battle_timer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BigWorld", 
    "FrontlinePreBattleTimer", 
    "PreBattleTimerBase", 
    "R", 
    "absolute_import", 
    "backport", 
    "functions"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FrontlinePreBattleTimer__getTitle", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer._FrontlinePreBattleTimer__getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PreBattleTimerBase__setTimeShiftCallback", 
    "_PreBattleTimerBase__updateTimer", 
    "_clearTimeShiftCallback", 
    "_dispose", 
    "_getMessage", 
    "_isDisplayWinCondition", 
    "_onHideAll", 
    "_onPrebattleHighlightsClose", 
    "_onPrebattleHighlightsStart", 
    "_populate", 
    "getControllerID", 
    "hideCountdown", 
    "lobbyContext", 
    "sessionProvider", 
    "setCountdown", 
    "setPeriod", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PrebattleTimerBaseMeta.PrebattleTimerBaseMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._PreBattleTimerBase__setTimeShiftCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._PreBattleTimerBase__updateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._clearTimeShiftCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._isDisplayWinCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._onHideAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._onPrebattleHighlightsClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._onPrebattleHighlightsStart

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.R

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

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer - **IMPORTS** -> gui.shared.utils.functions (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.prebattle_timers.timer_base.PreBattleTimerBase (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer._FrontlinePreBattleTimer__getTitle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.FrontlinePreBattleTimer.updateBattleCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **INHERITS** -> gui.Scaleform.daapi.view.meta.PrebattleTimerBaseMeta.PrebattleTimerBaseMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._isDisplayWinCondition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._onHideAll (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._PreBattleTimerBase__updateTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._PreBattleTimerBase__setTimeShiftCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.getControllerID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.setCountdown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._clearTimeShiftCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.updateBattleCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.setPeriod (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._getMessage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._onPrebattleHighlightsStart (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase.hideCountdown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer.PreBattleTimerBase._onPrebattleHighlightsClose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_pre_battle_timer - **IMPORTS** -> BigWorld (Runtime module namespace reference)