# gui.Scaleform.daapi.view.battle.shared.timers_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.timers_common
- **Objects:** 33
- **Updated:** 2026-12-02 11:00:54

## Objects

### gui.Scaleform.daapi.view.battle.shared.timers_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "PrecisePythonTimer", 
    "PythonTimer", 
    "TimeInterval", 
    "TimerComponent", 
    "absolute_import", 
    "decimal_round"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PrecisePythonTimer__clearShort1stPeriodCb", 
    "_PrecisePythonTimer__interval", 
    "_PrecisePythonTimer__onShort1stPeriodFinished", 
    "_PrecisePythonTimer__short1stPeriodCbId", 
    "_setViewSnapshot", 
    "_startTick", 
    "_stopTick", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._PrecisePythonTimer__clearShort1stPeriodCb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._PrecisePythonTimer__onShort1stPeriodFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_setViewSnapshot", 
    "_startTick", 
    "_stopTick", 
    "_tick", 
    "_timeInterval", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval._TimeInterval__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_finishTime", 
    "_hideView", 
    "_secondInRow", 
    "_showView", 
    "_startTick", 
    "_startTime", 
    "_stopTick", 
    "_totalTime", 
    "_typeID", 
    "_viewID", 
    "_viewObject", 
    "clear", 
    "finishTime", 
    "hide", 
    "show", 
    "totalTime", 
    "typeID", 
    "viewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._hideView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._showView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBubble)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.finishTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.totalTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.typeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.viewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.timers_common.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.isStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimeInterval.restart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._PrecisePythonTimer__clearShort1stPeriodCb (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PrecisePythonTimer._PrecisePythonTimer__onShort1stPeriodFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer._tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.finishTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.typeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.totalTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent.viewID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.timers_common - **IMPORTS** -> BigWorld (Runtime module namespace reference)