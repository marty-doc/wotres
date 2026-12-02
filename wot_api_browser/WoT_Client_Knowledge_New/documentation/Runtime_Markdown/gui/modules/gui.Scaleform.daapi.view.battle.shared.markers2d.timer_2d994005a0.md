# gui.Scaleform.daapi.view.battle.shared.markers2d.timer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.markers2d.timer
- **Objects:** 13
- **Updated:** 2026-12-02 11:00:49

## Objects

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/timer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "MarkerTimer", 
    "PythonTimer", 
    "absolute_import", 
    "math"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_MarkerTimer__animated", 
    "_MarkerTimer__isSourceVehicle", 
    "_MarkerTimer__showCountdown", 
    "_MarkerTimer__statusID", 
    "_MarkerTimer__vehicleID", 
    "_hideView", 
    "_setViewSnapshot", 
    "_showView", 
    "getStatusID", 
    "remove"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer._hideView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer._showView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer.getStatusID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.timer.PythonTimer._tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer.getStatusID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.timer.MarkerTimer._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.timer - **IMPORTS** -> math (Runtime module namespace reference)