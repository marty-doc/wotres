# last_stand.skeletons.difficulty_level_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/last_stand.skeletons.difficulty_level_controller
- **Objects:** 20
- **Updated:** 2026-12-02 11:21:39

## Objects

### last_stand.skeletons.difficulty_level_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IDifficultyLevelController", 
    "IGameController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IGameController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.difficulty_level_controller.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### last_stand.skeletons.difficulty_level_controller.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.difficulty_level_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

## Relationships

- last_stand.skeletons.difficulty_level_controller.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.skeletons.difficulty_level_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IGameController.fini (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IGameController.init (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IGameController.onConnected (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IGameController.onDisconnected (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IGameController.onLobbyInited (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.skeletons.difficulty_level_controller - **IMPORTS** -> typing (Runtime module namespace reference)