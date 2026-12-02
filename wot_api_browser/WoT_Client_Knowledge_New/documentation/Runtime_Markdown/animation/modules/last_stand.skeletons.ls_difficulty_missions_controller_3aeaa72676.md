# last_stand.skeletons.ls_difficulty_missions_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/last_stand.skeletons.ls_difficulty_missions_controller
- **Objects:** 26
- **Updated:** 2026-12-02 11:21:39

## Objects

### last_stand.skeletons.ls_difficulty_missions_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/skeletons/ls_difficulty_missions_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "ILSDifficultyMissionsController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.IGameController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "addArenaIDToCache", 
    "getAggregatedMissionRewards", 
    "getCompletedMissionsIndexByDifficulty", 
    "getIndexes", 
    "getMission", 
    "getMissionByIndex", 
    "getMissionIDByIndex", 
    "getMissionsCount", 
    "isArenaIDInCache", 
    "isEnabled", 
    "isProgressCompleted", 
    "missionsSorted", 
    "onDifficultyMissionsStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.addArenaIDToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getAggregatedMissionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMissionByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMissionIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMissionsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.isArenaIDInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.missionsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, difficulty)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

## Relationships

- last_stand.skeletons.ls_difficulty_missions_controller.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.skeletons.ls_difficulty_missions_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.IGameController.fini (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.IGameController.init (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onConnected (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onDisconnected (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.IGameController.onLobbyInited (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMissionIDByIndex (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.missionsSorted (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.isEnabled (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getIndexes (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.isProgressCompleted (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.addArenaIDToCache (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMissionByIndex (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMission (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getMissionsCount (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.isArenaIDInCache (Runtime class dictionary)
- last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_difficulty_missions_controller.ILSDifficultyMissionsController.getAggregatedMissionRewards (Runtime class dictionary)