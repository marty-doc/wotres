# comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player
- **Objects:** 10
- **Updated:** 2026-12-02 10:58:31

## Objects

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/start_countdown_sound_player.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "COUNTDOWN_STATE", 
    "Comp7StartTimerSoundPlayer", 
    "StartCountdownSoundPlayer", 
    "VEHICLE_SELECTION_BLOCK_DELAY", 
    "absolute_import"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.COUNTDOWN_STATE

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

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.Comp7StartTimerSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setCountdown"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.Comp7StartTimerSoundPlayer.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.Comp7StartTimerSoundPlayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StartCountdownSoundPlayer__checkNotReplay", 
    "_StartCountdownSoundPlayer__playSound", 
    "_StartCountdownSoundPlayer__updateSound", 
    "setCountdown"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__checkNotReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__updateSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.VEHICLE_SELECTION_BLOCK_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

## Relationships

- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.Comp7StartTimerSoundPlayer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.Comp7StartTimerSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.Comp7StartTimerSoundPlayer.setCountdown (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.COUNTDOWN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer - **INHERITS** -> gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__updateSound (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__playSound (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__checkNotReplay (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer.setCountdown (Runtime class dictionary)