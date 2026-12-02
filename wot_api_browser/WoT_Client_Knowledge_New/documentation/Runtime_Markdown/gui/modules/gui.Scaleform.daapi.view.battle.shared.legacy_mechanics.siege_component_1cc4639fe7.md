# gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component
- **Objects:** 36
- **Updated:** 2026-12-02 11:00:48

## Objects

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "TimeInterval", 
    "VEHICLE_SIEGE_STATE", 
    "_ActionScriptUpdater", 
    "_ComponentUpdater", 
    "_DefaultSiegeComponent", 
    "_PythonUpdater", 
    "_ReplaySiegeComponent", 
    "_SiegeComponent", 
    "absolute_import", 
    "createSiegeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval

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

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval._TimeInterval__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_startTick", 
    "_stopTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_deviceState", 
    "_isSmooth", 
    "_parentObj", 
    "_siegeState", 
    "_startTick", 
    "_staticMode", 
    "_stopTick", 
    "_timeLeft", 
    "_totalTime", 
    "clear", 
    "set_staticMode", 
    "show", 
    "staticMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.set_staticMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.staticMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._DefaultSiegeComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_finishTime", 
    "_startTick", 
    "_startTime", 
    "_stopTick", 
    "_tick", 
    "_timeInterval", 
    "_updateSnapshot", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._startTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._updateSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ReplaySiegeComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_clazz", 
    "_clearUpdater", 
    "_componentUpdater", 
    "_parentObj", 
    "_staticMode", 
    "clear", 
    "invalidate", 
    "set_staticMode", 
    "staticMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent._clearUpdater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime, timeLeft, siegeState, deviceState, isSmooth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.set_staticMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.staticMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.createSiegeComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (siegeModeIndicator, isReplayPlaying)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.isStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.restart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._DefaultSiegeComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.set_staticMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.staticMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.staticMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.set_staticMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent._clearUpdater (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._updateSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ReplaySiegeComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent (Runtime class __bases__)