# skeletons.gui.challenges

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.challenges
- **Objects:** 33
- **Updated:** 2026-12-02 11:22:46

## Objects

### skeletons.gui.challenges

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/challenges.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IChallengesController", 
    "IGameController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.activateChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.activeChallengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.availableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.challengesAvailableForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.getChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.getChallengeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.getNearestChallengeFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.getSoonEndingChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.getSoonEndingChallengesForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.getSortedChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.getTimeToNearestChallengeEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.getTimeToUpdateAvailableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.isChallengeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.isEnoughMoneyForRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.iterChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.restartChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID, isFree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IChallengesController.surrenderChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### skeletons.gui.challenges.IChallengesController.systemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.challenges.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.challenges.IGameController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.challenges.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.challenges.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- skeletons.gui.challenges.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.challenges.IGameController - **DECLARES_METHOD** -> skeletons.gui.challenges.IGameController.onLobbyStarted (Runtime class dictionary)
- skeletons.gui.challenges.IGameController - **DECLARES_METHOD** -> skeletons.gui.challenges.IGameController.fini (Runtime class dictionary)
- skeletons.gui.challenges.IGameController - **DECLARES_METHOD** -> skeletons.gui.challenges.IGameController.init (Runtime class dictionary)
- skeletons.gui.challenges.IGameController - **DECLARES_METHOD** -> skeletons.gui.challenges.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- skeletons.gui.challenges.IGameController - **DECLARES_METHOD** -> skeletons.gui.challenges.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- skeletons.gui.challenges.IGameController - **DECLARES_METHOD** -> skeletons.gui.challenges.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- skeletons.gui.challenges.IGameController - **DECLARES_METHOD** -> skeletons.gui.challenges.IGameController.onConnected (Runtime class dictionary)
- skeletons.gui.challenges.IGameController - **DECLARES_METHOD** -> skeletons.gui.challenges.IGameController.onServerReplayExiting (Runtime class dictionary)
- skeletons.gui.challenges.IGameController - **DECLARES_METHOD** -> skeletons.gui.challenges.IGameController.onDisconnected (Runtime class dictionary)
- skeletons.gui.challenges.IGameController - **DECLARES_METHOD** -> skeletons.gui.challenges.IGameController.onServerReplayEntering (Runtime class dictionary)
- skeletons.gui.challenges.IGameController - **DECLARES_METHOD** -> skeletons.gui.challenges.IGameController.onLobbyInited (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.getSortedChallenges (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_PROPERTY** -> skeletons.gui.challenges.IChallengesController.systemConfig (Runtime property descriptor)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.surrenderChallenge (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.iterChallenges (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.restartChallenge (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.getChallengeProgress (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_PROPERTY** -> skeletons.gui.challenges.IChallengesController.isEnabled (Runtime property descriptor)
- skeletons.gui.challenges.IChallengesController - **DECLARES_PROPERTY** -> skeletons.gui.challenges.IChallengesController.activeChallengeID (Runtime property descriptor)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.availableChallenges (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.activateChallenge (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- skeletons.gui.challenges.IChallengesController - **DECLARES_METHOD** -> skeletons.gui.challenges.IChallengesController.getChallenge (Runtime class dictionary)
- skeletons.gui.challenges - **IMPORTS** -> typing (Runtime module namespace reference)