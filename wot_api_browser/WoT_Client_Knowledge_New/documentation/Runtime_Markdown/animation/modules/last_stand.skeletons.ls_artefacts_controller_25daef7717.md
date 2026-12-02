# last_stand.skeletons.ls_artefacts_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/last_stand.skeletons.ls_artefacts_controller
- **Objects:** 45
- **Updated:** 2026-12-02 11:21:39

## Objects

### last_stand.skeletons.ls_artefacts_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "ILSArtefactsController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.IGameController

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

### last_stand.skeletons.ls_artefacts_controller.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### last_stand.skeletons.ls_artefacts_controller.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "artefactsSorted", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "onArtefactSettingsUpdated", 
    "onArtefactStatusUpdated", 
    "onProgressPointsUpdated", 
    "openArtefact", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.artefactsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.geArtefactIDFromOpenToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefactIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefactProgressPointsCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefactsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getAvailableArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getCurrentArtefactProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getLastUnopenedArtefactId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getMainGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getMaxArtefactsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getProgressPointsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getRareAttachmentsFromArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isArtefactHasLootBoxGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isArtefactOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isArtefactReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isFinalArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isKingRewardArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isProgressCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.openArtefact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID, isSkipQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.regularArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.remainNotOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, artefactID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.resetSelectedArtefactID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.selectedArtefactID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

## Relationships

- last_stand.skeletons.ls_artefacts_controller.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.skeletons.ls_artefacts_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.IGameController.fini (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.IGameController.init (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.IGameController.onConnected (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.IGameController.onDisconnected (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.IGameController.onLobbyInited (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_PROPERTY** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController - **DECLARES_METHOD** -> last_stand.skeletons.ls_artefacts_controller.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.skeletons.ls_artefacts_controller - **IMPORTS** -> typing (Runtime module namespace reference)