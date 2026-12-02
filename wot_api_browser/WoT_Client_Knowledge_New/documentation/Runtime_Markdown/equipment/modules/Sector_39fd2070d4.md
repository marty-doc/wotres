# Sector

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Sector
- **Objects:** 17
- **Updated:** 2026-12-02 10:57:04

## Objects

### Sector

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/Sector.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BORDER_VISUALISATION_DASH_DIMENSIONS", 
    "BORDER_VISUALISATION_GAP_LENGTH", 
    "BigWorld", 
    "ID_IN_PLAYER_GROUP_TO_MAP_ACTIVITY_LEAD_TIME", 
    "LOG_DEBUG", 
    "MapActivities", 
    "Math", 
    "SECTOR_LOCATION_TO_MAP_ACTIVITY", 
    "SECTOR_STATE", 
    "Sector", 
    "absolute_import", 
    "g_replayEvents", 
    "items", 
    "partial"
  ]
}

### Sector.BORDER_VISUALISATION_GAP_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### Sector.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### Sector.SECTOR_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BOMBING", 
    "CAPTURED", 
    "CLOSED", 
    "OPEN", 
    "TRANSITION"
  ], 
  "bases": []
}

### Sector.Sector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_Sector__cancelCallback", 
    "_Sector__explosionFinished", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "setSectorBombing", 
    "set_lengthX", 
    "set_lengthZ", 
    "set_state", 
    "showBomb", 
    "startSectorBombingMapActivities"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### Sector.Sector._Sector__cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Sector.Sector"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### Sector.Sector._Sector__explosionFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Sector.Sector"
}

**Additional Topics:** Visual Effects

### Sector.Sector.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.setSectorBombing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, dir_, effectsIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.set_lengthX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.set_lengthZ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.set_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.showBomb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Sector.Sector"
}

### Sector.Sector.startSectorBombingMapActivities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actualTargetTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Sector.Sector"
}

### Sector.g_replayEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Events and Handlers, Replays and Battle Recording

### Sector.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- Sector.Sector - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- Sector.Sector - **DECLARES_METHOD** -> Sector.Sector._Sector__explosionFinished (Runtime class dictionary)
- Sector.Sector - **DECLARES_METHOD** -> Sector.Sector.set_state (Runtime class dictionary)
- Sector.Sector - **DECLARES_METHOD** -> Sector.Sector.startSectorBombingMapActivities (Runtime class dictionary)
- Sector.Sector - **DECLARES_METHOD** -> Sector.Sector.onEnterWorld (Runtime class dictionary)
- Sector.Sector - **DECLARES_METHOD** -> Sector.Sector._Sector__cancelCallback (Runtime class dictionary)
- Sector.Sector - **DECLARES_METHOD** -> Sector.Sector.set_lengthZ (Runtime class dictionary)
- Sector.Sector - **DECLARES_METHOD** -> Sector.Sector.setSectorBombing (Runtime class dictionary)
- Sector.Sector - **DECLARES_METHOD** -> Sector.Sector.onLeaveWorld (Runtime class dictionary)
- Sector.Sector - **DECLARES_METHOD** -> Sector.Sector.set_lengthX (Runtime class dictionary)
- Sector.Sector - **DECLARES_METHOD** -> Sector.Sector.showBomb (Runtime class dictionary)
- Sector.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Sector - **IMPORTS** -> items (Runtime module namespace reference)
- Sector - **IMPORTS** -> MapActivities (Runtime module namespace reference)
- Sector - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- Sector - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- Sector - **IMPORTS** -> Math (Runtime module namespace reference)