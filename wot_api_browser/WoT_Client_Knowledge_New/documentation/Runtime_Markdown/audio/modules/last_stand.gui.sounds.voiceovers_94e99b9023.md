# last_stand.gui.sounds.voiceovers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/last_stand.gui.sounds.voiceovers
- **Objects:** 15
- **Updated:** 2026-12-02 11:21:37

## Objects

### last_stand.gui.sounds.voiceovers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/sounds/voiceovers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "IDifficultyLevelController", 
    "LOG_VO", 
    "Voiceover", 
    "absolute_import", 
    "dependency", 
    "getSoundNotifications", 
    "isSoundPlayed", 
    "playSound", 
    "setSoundPlayed"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getCurrentQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLastSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLevelsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getSelectedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.sounds.voiceovers.IDifficultyLevelController.selectLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.voiceovers.IDifficultyLevelController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.sounds.voiceovers.LOG_VO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.voiceovers.Voiceover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_difficultyCtrl", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.voiceovers.Voiceover.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.voiceovers.Voiceover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.voiceovers.getSoundNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.sounds.voiceovers.isSoundPlayed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, difficultyLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.voiceovers.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.voiceovers.setSoundPlayed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, difficultyLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- last_stand.gui.sounds.voiceovers.Voiceover - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.voiceovers.Voiceover - **DECLARES_METHOD** -> last_stand.gui.sounds.voiceovers.Voiceover.play (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.sounds.voiceovers.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers.IDifficultyLevelController - **DECLARES_METHOD** -> last_stand.gui.sounds.voiceovers.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.sounds.voiceovers - **IMPORTS** -> BigWorld (Runtime module namespace reference)