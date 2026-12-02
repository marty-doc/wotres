# story_mode.skeletons.voiceover_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/story_mode.skeletons.voiceover_controller
- **Objects:** 19
- **Updated:** 2026-12-02 11:23:02

## Objects

### story_mode.skeletons.voiceover_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/skeletons/voiceover_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "IVoiceoverManager", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### story_mode.skeletons.voiceover_controller.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### story_mode.skeletons.voiceover_controller.IVoiceoverManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "currentCtx", 
    "currentSubtitle", 
    "isPlaying", 
    "playVoiceover", 
    "stopVoiceover"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IVoiceoverManager.currentCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.voiceover_controller.IVoiceoverManager"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IVoiceoverManager.currentSubtitle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.voiceover_controller.IVoiceoverManager"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IVoiceoverManager.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.voiceover_controller.IVoiceoverManager"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IVoiceoverManager.playVoiceover

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IVoiceoverManager"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.voiceover_controller.IVoiceoverManager.stopVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.voiceover_controller.IVoiceoverManager"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

## Relationships

- story_mode.skeletons.voiceover_controller.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.skeletons.voiceover_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IGameController.fini (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IGameController.init (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IGameController.onConnected (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IGameController.onDisconnected (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IGameController.onLobbyInited (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IVoiceoverManager - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.skeletons.voiceover_controller.IVoiceoverManager - **DECLARES_PROPERTY** -> story_mode.skeletons.voiceover_controller.IVoiceoverManager.currentCtx (Runtime property descriptor)
- story_mode.skeletons.voiceover_controller.IVoiceoverManager - **DECLARES_PROPERTY** -> story_mode.skeletons.voiceover_controller.IVoiceoverManager.isPlaying (Runtime property descriptor)
- story_mode.skeletons.voiceover_controller.IVoiceoverManager - **DECLARES_PROPERTY** -> story_mode.skeletons.voiceover_controller.IVoiceoverManager.currentSubtitle (Runtime property descriptor)
- story_mode.skeletons.voiceover_controller.IVoiceoverManager - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IVoiceoverManager.stopVoiceover (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller.IVoiceoverManager - **DECLARES_METHOD** -> story_mode.skeletons.voiceover_controller.IVoiceoverManager.playVoiceover (Runtime class dictionary)
- story_mode.skeletons.voiceover_controller - **IMPORTS** -> typing (Runtime module namespace reference)