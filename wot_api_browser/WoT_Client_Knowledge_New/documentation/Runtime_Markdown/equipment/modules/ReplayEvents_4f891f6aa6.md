# ReplayEvents

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ReplayEvents
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:03

## Objects

### ReplayEvents

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ReplayEvents.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Event", 
    "_ReplayEvents", 
    "absolute_import", 
    "g_replayEvents"
  ]
}

**Additional Topics:** Events and Handlers, Replays and Battle Recording

### ReplayEvents._ReplayEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "callOnTimeWarpFinish", 
    "callOnTimeWarpStart", 
    "isLastWarpRewind", 
    "isPlaying", 
    "isRecording", 
    "isTimeWarp", 
    "onPlaying", 
    "onRecording"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Replays and Battle Recording

### ReplayEvents._ReplayEvents.callOnTimeWarpFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Replays and Battle Recording

### ReplayEvents._ReplayEvents.callOnTimeWarpStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isRewind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Replays and Battle Recording

### ReplayEvents._ReplayEvents.isLastWarpRewind

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Events and Handlers, Replays and Battle Recording

### ReplayEvents._ReplayEvents.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Events and Handlers, Replays and Battle Recording

### ReplayEvents._ReplayEvents.isRecording

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Replays and Battle Recording, Events and Handlers

### ReplayEvents._ReplayEvents.isTimeWarp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Events and Handlers, Replays and Battle Recording

### ReplayEvents._ReplayEvents.onPlaying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Events and Handlers, Replays and Battle Recording

### ReplayEvents._ReplayEvents.onRecording

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Replays and Battle Recording, Events and Handlers

### ReplayEvents.g_replayEvents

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

## Relationships

- ReplayEvents._ReplayEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ReplayEvents._ReplayEvents - **DECLARES_PROPERTY** -> ReplayEvents._ReplayEvents.isPlaying (Runtime property descriptor)
- ReplayEvents._ReplayEvents - **DECLARES_METHOD** -> ReplayEvents._ReplayEvents.callOnTimeWarpFinish (Runtime class dictionary)
- ReplayEvents._ReplayEvents - **DECLARES_PROPERTY** -> ReplayEvents._ReplayEvents.isRecording (Runtime property descriptor)
- ReplayEvents._ReplayEvents - **DECLARES_METHOD** -> ReplayEvents._ReplayEvents.callOnTimeWarpStart (Runtime class dictionary)
- ReplayEvents._ReplayEvents - **DECLARES_PROPERTY** -> ReplayEvents._ReplayEvents.isTimeWarp (Runtime property descriptor)
- ReplayEvents._ReplayEvents - **DECLARES_METHOD** -> ReplayEvents._ReplayEvents.onRecording (Runtime class dictionary)
- ReplayEvents._ReplayEvents - **DECLARES_METHOD** -> ReplayEvents._ReplayEvents.onPlaying (Runtime class dictionary)
- ReplayEvents._ReplayEvents - **DECLARES_PROPERTY** -> ReplayEvents._ReplayEvents.isLastWarpRewind (Runtime property descriptor)
- ReplayEvents - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- ReplayEvents - **IMPORTS** -> Event (Runtime module namespace reference)