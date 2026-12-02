# VOIP.VOIPHandler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VOIP.VOIPHandler
- **Objects:** 34
- **Updated:** 2026-12-02 10:57:08

## Objects

### VOIP.VOIPHandler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VOIP/VOIPHandler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "MESSAGE_IDS", 
    "MSG_CAPTURE_DEVICES", 
    "MSG_LOG", 
    "MSG_LOGIN_STATE_CHANGE", 
    "MSG_MUTE_LOCAL_MIC", 
    "MSG_NETWORK_TEST", 
    "MSG_PARTICIPANT_ADDED", 
    "MSG_PARTICIPANT_REMOVED", 
    "MSG_PARTICIPANT_UPDATED", 
    "MSG_SESSION_ADDED", 
    "MSG_SESSION_REMOVED", 
    "MSG_SET_CAPTURE_DEVICE", 
    "MSG_SET_LOCAL_MIC_VOLUME", 
    "MSG_SET_LOCAL_SPEAKER_VOLUME", 
    "MSG_VOIP_DESTROYED", 
    "MSG_VOIP_INITED", 
    "VOIPHandler", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "noexcept"
  ]
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_CAPTURE_DEVICES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_LOG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_LOGIN_STATE_CHANGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_MUTE_LOCAL_MIC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_NETWORK_TEST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### VOIP.VOIPHandler.MSG_PARTICIPANT_ADDED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_PARTICIPANT_REMOVED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_PARTICIPANT_UPDATED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

62

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_SESSION_ADDED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

42

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_SESSION_REMOVED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

43

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_SET_CAPTURE_DEVICE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_SET_LOCAL_MIC_VOLUME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

21

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_SET_LOCAL_SPEAKER_VOLUME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.MSG_VOIP_DESTROYED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Damage and Destruction, Events and Handlers

### VOIP.VOIPHandler.MSG_VOIP_INITED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "onCaptureDevicesArrived", 
    "onLog", 
    "onLoginStateChange", 
    "onMuteLocalMic", 
    "onNetworkTest", 
    "onParticipantAdded", 
    "onParticipantRemoved", 
    "onParticipantUpdated", 
    "onSessionAdded", 
    "onSessionRemoved", 
    "onSetCaptureDevice", 
    "onSetLocalMicVolume", 
    "onSetLocalSpeakerVolume", 
    "onVoipDestroyed", 
    "onVoipInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onCaptureDevicesArrived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onLoginStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onMuteLocalMic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onNetworkTest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### VOIP.VOIPHandler.VOIPHandler.onParticipantAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onParticipantRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onParticipantUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onSessionAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onSessionRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onSetCaptureDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onSetLocalMicVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onSetLocalSpeakerVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onVoipDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Damage and Destruction, Events and Handlers

### VOIP.VOIPHandler.VOIPHandler.onVoipInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler"
}

**Additional Topics:** Events and Handlers

### VOIP.VOIPHandler._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### VOIP.VOIPHandler.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

## Relationships

- VOIP.VOIPHandler.VOIPHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onSetLocalSpeakerVolume (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onParticipantRemoved (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onParticipantUpdated (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onParticipantAdded (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onMuteLocalMic (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onVoipDestroyed (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onLog (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onCaptureDevicesArrived (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onNetworkTest (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onLoginStateChange (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onSetLocalMicVolume (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onSessionRemoved (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onVoipInited (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onSessionAdded (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler - **DECLARES_METHOD** -> VOIP.VOIPHandler.VOIPHandler.onSetCaptureDevice (Runtime class dictionary)
- VOIP.VOIPHandler - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- VOIP.VOIPHandler - **IMPORTS** -> logging (Runtime module namespace reference)