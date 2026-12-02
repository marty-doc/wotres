# last_stand.skeletons.ls_story_point_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/last_stand.skeletons.ls_story_point_controller
- **Objects:** 20
- **Updated:** 2026-12-02 11:21:40

## Objects

### last_stand.skeletons.ls_story_point_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/skeletons/ls_story_point_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IGameController", 
    "ILSStoryPointController", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.IGameController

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

### last_stand.skeletons.ls_story_point_controller.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### last_stand.skeletons.ls_story_point_controller.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "FIRST_STORY_POINT_INDEX", 
    "getIndex", 
    "getStoryPointIDByIndex", 
    "getStoryPointsCount", 
    "isStoryPointReceived", 
    "onStoryPointStatusUpdated", 
    "selectedStoryPointID", 
    "storyPoints"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storyPointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.getStoryPointIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.getStoryPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.isStoryPointReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storyPointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.selectedStoryPointID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.storyPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

## Relationships

- last_stand.skeletons.ls_story_point_controller.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.skeletons.ls_story_point_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.IGameController.fini (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.IGameController.init (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.IGameController.onConnected (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.IGameController.onDisconnected (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.IGameController.onLobbyInited (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.getIndex (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.getStoryPointsCount (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.getStoryPointIDByIndex (Runtime class dictionary)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController - **DECLARES_PROPERTY** -> last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.selectedStoryPointID (Runtime property descriptor)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController - **DECLARES_PROPERTY** -> last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.storyPoints (Runtime property descriptor)
- last_stand.skeletons.ls_story_point_controller.ILSStoryPointController - **DECLARES_METHOD** -> last_stand.skeletons.ls_story_point_controller.ILSStoryPointController.isStoryPointReceived (Runtime class dictionary)