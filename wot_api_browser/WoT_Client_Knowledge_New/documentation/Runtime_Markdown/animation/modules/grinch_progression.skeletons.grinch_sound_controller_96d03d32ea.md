# grinch_progression.skeletons.grinch_sound_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/grinch_progression.skeletons.grinch_sound_controller
- **Objects:** 14
- **Updated:** 2026-12-02 11:00:39

## Objects

### grinch_progression.skeletons.grinch_sound_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/skeletons/grinch_sound_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IGameController", 
    "IGrinchSoundController", 
    "absolute_import"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.grinch_sound_controller.IGameController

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

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.grinch_sound_controller.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.grinch_sound_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.grinch_sound_controller.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.grinch_sound_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.grinch_sound_controller.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.grinch_sound_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.grinch_sound_controller.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.grinch_sound_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.grinch_sound_controller.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.grinch_sound_controller.IGameController"
}

**Additional Topics:** Entities and Components, Sound and Audio, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.grinch_sound_controller.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.grinch_sound_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.grinch_sound_controller.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.grinch_sound_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.grinch_sound_controller.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.grinch_sound_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.grinch_sound_controller.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.grinch_sound_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.grinch_sound_controller.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.grinch_sound_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch_progression.skeletons.grinch_sound_controller.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.grinch_sound_controller.IGameController"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch_progression.skeletons.grinch_sound_controller.IGrinchSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Progression and Economy

## Relationships

- grinch_progression.skeletons.grinch_sound_controller.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.skeletons.grinch_sound_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.grinch_sound_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- grinch_progression.skeletons.grinch_sound_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.grinch_sound_controller.IGameController.fini (Runtime class dictionary)
- grinch_progression.skeletons.grinch_sound_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.grinch_sound_controller.IGameController.init (Runtime class dictionary)
- grinch_progression.skeletons.grinch_sound_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.grinch_sound_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- grinch_progression.skeletons.grinch_sound_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.grinch_sound_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- grinch_progression.skeletons.grinch_sound_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.grinch_sound_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.skeletons.grinch_sound_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.grinch_sound_controller.IGameController.onConnected (Runtime class dictionary)
- grinch_progression.skeletons.grinch_sound_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.grinch_sound_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- grinch_progression.skeletons.grinch_sound_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.grinch_sound_controller.IGameController.onDisconnected (Runtime class dictionary)
- grinch_progression.skeletons.grinch_sound_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.grinch_sound_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- grinch_progression.skeletons.grinch_sound_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.grinch_sound_controller.IGameController.onLobbyInited (Runtime class dictionary)
- grinch_progression.skeletons.grinch_sound_controller.IGrinchSoundController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)