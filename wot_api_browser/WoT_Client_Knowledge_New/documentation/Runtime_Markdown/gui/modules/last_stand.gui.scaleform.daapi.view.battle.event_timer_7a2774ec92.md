# last_stand.gui.scaleform.daapi.view.battle.event_timer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.event_timer
- **Objects:** 56
- **Updated:** 2026-12-02 11:21:17

## Objects

### last_stand.gui.scaleform.daapi.view.battle.event_timer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/event_timer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "EventTimer", 
    "EventTimerMeta", 
    "IBattleSessionProvider", 
    "IntEnum", 
    "_AlarmTime", 
    "_AlertState", 
    "absolute_import", 
    "dependency"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ALERT_STATE_DISABLED", 
    "_ALERT_STATE_ENABLED", 
    "_COLOR", 
    "_HTML_TEMPLATE_PATH", 
    "_ONE_MINUTE_SECONDS", 
    "_dispose", 
    "_hideTimer", 
    "_onTimerUpdated", 
    "_populate", 
    "lsBattleGuiCtrl", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EventTimerMeta.EventTimerMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._hideTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._onTimerUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, prev, lastPhase, isTimerAlarmEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_playFxS", 
    "as_setTimerStateS", 
    "as_updateProgressBarS", 
    "as_updateTimeS", 
    "as_updateTitleS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_playFxS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_setTimerStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_updateProgressBarS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, vis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_updateTimeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_updateTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer.IntEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer.IntEnum"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer._AlarmTime

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "FIRST", 
    "LAST", 
    "SECOND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer._AlarmTime._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer._AlarmTime"
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer._AlertState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.event_timer._AlertState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.event_timer._AlertState"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.event_timer._AlarmTime - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer._AlarmTime - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer._AlarmTime._member_type_ (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer._AlertState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer._AlertState - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer._AlertState._member_type_ (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_updateTimeS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_playFxS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_updateTitleS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_setTimerStateS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimerMeta.as_updateProgressBarS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IntEnum - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IntEnum._member_type_ (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer - **INHERITS** -> gui.Scaleform.daapi.view.meta.EventTimerMeta.EventTimerMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._onTimerUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.EventTimer._hideTimer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.event_timer.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)