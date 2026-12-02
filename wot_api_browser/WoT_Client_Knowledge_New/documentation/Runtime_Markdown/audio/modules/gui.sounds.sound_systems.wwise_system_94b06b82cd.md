# gui.sounds.sound_systems.wwise_system

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.sounds.sound_systems.wwise_system
- **Objects:** 53
- **Updated:** 2026-12-02 11:17:38

## Objects

### gui.sounds.sound_systems.wwise_system

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/sounds/sound_systems/wwise_system.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "SPEAKERS_CONFIG", 
    "Sound", 
    "SoundSystemAbstract", 
    "SoundSystems", 
    "WWISE", 
    "WWISESoundSystem", 
    "_BATTLE", 
    "_BATTLE_LOADING", 
    "_BATTLE_RESULT", 
    "_EnvironmentListNode", 
    "_EnvironmentStatesSubSys", 
    "_LAPTOP_SOUND_PRESET", 
    "_LOBBY", 
    "_LOGIN", 
    "_QUEUE", 
    "_envTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SPEAKERS_CONFIG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AUTO_DETECTION", 
    "RANGE", 
    "SPEAKER_SETUP_2_0", 
    "SPEAKER_SETUP_5_1", 
    "SPEAKER_SETUP_7_1"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "disableDynamicPreset", 
    "enableDynamicPreset", 
    "fini", 
    "getID", 
    "getSystemSpeakersPresetID", 
    "getUserSpeakersPresetID", 
    "init", 
    "isMSR", 
    "onEnvStart", 
    "onEnvStop", 
    "sendGlobalEvent", 
    "setBassBoost", 
    "setSoundSystem", 
    "setUserSpeakersPresetID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.disableDynamicPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.enableDynamicPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.getSystemSpeakersPresetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.getUserSpeakersPresetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.isMSR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.onEnvStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, environment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.onEnvStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, environment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.sendGlobalEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.setBassBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.setSoundSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.setUserSpeakersPresetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystemAbstract"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "UNKNOWN", 
    "WWISE", 
    "getUserName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.SoundSystems.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, sysID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.SoundSystems"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "disableDynamicPreset", 
    "enableDynamicPreset", 
    "getID", 
    "getSystemSpeakersPresetID", 
    "getUserSpeakersPresetID", 
    "isMSR", 
    "onEnvStart", 
    "onEnvStop", 
    "sendGlobalEvent", 
    "setBassBoost", 
    "setSoundSystem", 
    "setUserSpeakersPresetID"
  ], 
  "bases": [
    "gui.sounds.abstract.SoundSystemAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.disableDynamicPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.enableDynamicPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.getSystemSpeakersPresetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.getUserSpeakersPresetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.isMSR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.onEnvStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, environment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.onEnvStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, environment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.sendGlobalEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.setBassBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.setSoundSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundSystemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system.WWISESoundSystem.setUserSpeakersPresetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system.WWISESoundSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._BATTLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._BATTLE_LOADING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._BATTLE_RESULT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_EnvironmentListNode__cbkID", 
    "_EnvironmentListNode__enterState", 
    "_EnvironmentListNode__envID", 
    "_EnvironmentListNode__environment", 
    "_EnvironmentListNode__exitState", 
    "_EnvironmentListNode__next", 
    "_EnvironmentListNode__prev", 
    "_EnvironmentListNode__setEnterState", 
    "_EnvironmentListNode__setExitState", 
    "popEnv", 
    "pushEnv", 
    "setDelayedEnter", 
    "setNext", 
    "setPrev"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode._EnvironmentListNode__setEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode._EnvironmentListNode__setExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode.popEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode.pushEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextNode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode.setDelayedEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode.setNext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._EnvironmentListNode.setPrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentListNode"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_envStateDefs", 
    "onEnvStart", 
    "onEnvStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys.onEnvStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, environment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys.onEnvStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newEnvironment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._LAPTOP_SOUND_PRESET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._LOBBY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._LOGIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_systems.wwise_system._QUEUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Platform and System Integration

## Relationships

- gui.sounds.sound_systems.wwise_system - **IMPORTS** -> Sound (Runtime module namespace reference)
- gui.sounds.sound_systems.wwise_system.SoundSystems - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.sound_systems.wwise_system.SoundSystems - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystems.getUserName (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system._EnvironmentListNode._EnvironmentListNode__setExitState (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system._EnvironmentListNode.pushEnv (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system._EnvironmentListNode.setDelayedEnter (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system._EnvironmentListNode.popEnv (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system._EnvironmentListNode._EnvironmentListNode__setEnterState (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system._EnvironmentListNode.setNext (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentListNode - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system._EnvironmentListNode.setPrev (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.onEnvStart (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.onEnvStop (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.setBassBoost (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.fini (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.isMSR (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.getID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.sendGlobalEvent (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.disableDynamicPreset (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.enableDynamicPreset (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.init (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.setSoundSystem (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.getUserSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.getSystemSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.SoundSystemAbstract - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.SoundSystemAbstract.setUserSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.sounds.sound_systems.wwise_system.SPEAKERS_CONFIG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys.onEnvStart (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system._EnvironmentStatesSubSys.onEnvStop (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **INHERITS** -> gui.sounds.abstract.SoundSystemAbstract (Runtime class __bases__)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.WWISESoundSystem.disableDynamicPreset (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.WWISESoundSystem.onEnvStart (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.WWISESoundSystem.onEnvStop (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.WWISESoundSystem.enableDynamicPreset (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.WWISESoundSystem.getID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.WWISESoundSystem.isMSR (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.WWISESoundSystem.setSoundSystem (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.WWISESoundSystem.getUserSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.WWISESoundSystem.getSystemSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.WWISESoundSystem.setUserSpeakersPresetID (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.WWISESoundSystem.sendGlobalEvent (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system.WWISESoundSystem - **DECLARES_METHOD** -> gui.sounds.sound_systems.wwise_system.WWISESoundSystem.setBassBoost (Runtime class dictionary)
- gui.sounds.sound_systems.wwise_system - **IMPORTS** -> BigWorld (Runtime module namespace reference)