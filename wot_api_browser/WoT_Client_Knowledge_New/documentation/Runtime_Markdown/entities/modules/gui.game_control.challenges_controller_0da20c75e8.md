# gui.game_control.challenges_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.challenges_controller
- **Objects:** 220
- **Updated:** 2026-12-02 11:05:14

## Objects

### gui.game_control.challenges_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/challenges_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ActivateChallengeProcessor", 
    "AwardsManager", 
    "CHALLENGES_PDATA_KEY", 
    "ChallengeItem", 
    "ChallengeTokenPrefixes", 
    "ChallengeTokenType", 
    "ChallengesController", 
    "Configs", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "IChallengesController", 
    "IItemsCache", 
    "ILobbyContext", 
    "Money", 
    "Notifiable", 
    "RestartChallengeProcessor", 
    "SimpleNotifier", 
    "SurrenderChallengeProcessor", 
    "TIME_BEFORE_END_OF_EXPIRATION", 
    "absolute_import", 
    "adisp_process", 
    "checkIsEnabled", 
    "dependency", 
    "findFirst", 
    "isChallengeToken", 
    "pushMessagesFromResult", 
    "serverSettingsChangeListener", 
    "time_utils", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ActivateChallengeProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ActivateChallengeProcessor__ACTION_TYPE", 
    "_getMessageKey", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.challenges_controller.ActivateChallengeProcessor._getMessageKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ActivateChallengeProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.challenges_controller.ActivateChallengeProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ActivateChallengeProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.challenges_controller.ActivateChallengeProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ActivateChallengeProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.challenges_controller.AwardsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AwardsManager__bonusesLayout", 
    "composeBonuses", 
    "composeVisibleBonuses", 
    "finalize", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "sortMergeBonuses", 
    "sortVisibleBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.AwardsManager.composeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.AwardsManager.composeVisibleBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.AwardsManager.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.AwardsManager.hideInvisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.AwardsManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.AwardsManager.sortBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.AwardsManager.sortMergeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.AwardsManager.sortVisibleBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.AwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.CHALLENGES_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

challenges

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_ChallengeItem__eventsCache", 
    "_ChallengeItem__itemsCache", 
    "allowedCompletions", 
    "attempts", 
    "challengeID", 
    "challengeType", 
    "difficulty", 
    "expireTime", 
    "finishTime", 
    "freeRestartsPerCompletion", 
    "getTokenID", 
    "isAvailable", 
    "isExpiringSoon", 
    "isVisited", 
    "iterQuests", 
    "mainRewardType", 
    "name", 
    "priority", 
    "questsIDs", 
    "restartPrice", 
    "startTime", 
    "usedFreeRestarts"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.allowedCompletions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.attempts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.challengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.challengeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.difficulty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.expireTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.finishTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.freeRestartsPerCompletion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.getTokenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.isExpiringSoon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.isVisited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.iterQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.challenges_controller.ChallengeItem.mainRewardType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.challenges_controller.ChallengeItem.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.priority

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.questsIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.challenges_controller.ChallengeItem.restartPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.startTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeItem.usedFreeRestarts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengeItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeTokenPrefixes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "ATTEMPT", 
    "BASE", 
    "QUEST", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengeTokenType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "ATTEMPT", 
    "QUEST", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_ChallengesController__challengesFinishUpdate", 
    "_ChallengesController__challengesStartUpdate", 
    "_ChallengesController__getCount", 
    "_ChallengesController__itemsCache", 
    "_ChallengesController__lobbyContext", 
    "_ChallengesController__onChallengesClientUpdated", 
    "_ChallengesController__onServerSettingsChanged", 
    "_ChallengesController__onTokensUpdated", 
    "_ChallengesController__stop", 
    "_ChallengesController__updateChallengeData", 
    "_ChallengesController__updateChallengesProgress", 
    "_ChallengesController__updateTokensInfo", 
    "_getCallbacks", 
    "_getEvents", 
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challenges", 
    "challengesAvailableForCompletions", 
    "fini", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToRemindChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "init", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.challenges.IChallengesController", 
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController._ChallengesController__challengesFinishUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController._ChallengesController__challengesStartUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController._ChallengesController__getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenKey, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController._ChallengesController__onChallengesClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController._ChallengesController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.challenges_controller.ChallengesController._ChallengesController__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController._ChallengesController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController._ChallengesController__updateChallengeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController._ChallengesController__updateChallengesProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokensData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController._ChallengesController__updateTokensInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.challenges_controller.ChallengesController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.challenges_controller.ChallengesController.activateChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.activeChallengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.availableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.challenges

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.challengesAvailableForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.getChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.getChallengeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.getNearestChallengeFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.getSoonEndingChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.getSoonEndingChallengesForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.getSortedChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.getTimeToNearestChallengeEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.getTimeToRemindChallengeEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.getTimeToUpdateAvailableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.isChallengeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.isEnoughMoneyForRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.iterChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.restartChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ChallengesController.surrenderChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.game_control.challenges_controller.ChallengesController.systemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.challenges_controller.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.challenges_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.challenges_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.challenges_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.challenges_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.challenges_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.challenges_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.challenges_controller.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.challenges_controller.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.challenges_controller.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.challenges_controller.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.game_control.challenges_controller.IChallengesController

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.activateChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.activeChallengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.availableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.challengesAvailableForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.getChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.getChallengeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.getNearestChallengeFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.getSoonEndingChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.getSoonEndingChallengesForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.getSortedChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.getTimeToNearestChallengeEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.getTimeToUpdateAvailableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.isChallengeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.isEnoughMoneyForRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.iterChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.restartChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID, isFree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IChallengesController.surrenderChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.game_control.challenges_controller.IChallengesController.systemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.IChallengesController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Resources and Configuration

### gui.game_control.challenges_controller.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.challenges_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.challenges_controller.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.challenges_controller.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.challenges_controller.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.challenges_controller.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.challenges_controller.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.challenges_controller.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.challenges_controller.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.challenges_controller.RestartChallengeProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RestartChallengeProcessor__ACTION_TYPE", 
    "_getMessageKey", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.challenges_controller.RestartChallengeProcessor._getMessageKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.RestartChallengeProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.challenges_controller.RestartChallengeProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.RestartChallengeProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.challenges_controller.RestartChallengeProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.RestartChallengeProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.challenges_controller.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.challenges_controller.SurrenderChallengeProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SurrenderChallengeProcessor__ACTION_TYPE", 
    "_getMessageKey", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.challenges._ChallengesProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Graphics and Rendering

### gui.game_control.challenges_controller.SurrenderChallengeProcessor._getMessageKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.SurrenderChallengeProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Graphics and Rendering

### gui.game_control.challenges_controller.SurrenderChallengeProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.SurrenderChallengeProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.challenges_controller.SurrenderChallengeProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.challenges_controller.SurrenderChallengeProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.challenges_controller.TIME_BEFORE_END_OF_EXPIRATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86460

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.challenges_controller.checkIsEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.isChallengeToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.pushMessagesFromResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resultMsg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.challenges_controller.serverSettingsChangeListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*configKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.challenges_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.game_control.challenges_controller.ChallengeTokenPrefixes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.challenges_controller.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.challenges_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.challenges_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.game_control.challenges_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.challenges_controller.EventsHandler._getListeners (Runtime class dictionary)
- gui.game_control.challenges_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.challenges_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.game_control.challenges_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.challenges_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.game_control.challenges_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.challenges_controller.EventsHandler._subscribe (Runtime class dictionary)
- gui.game_control.challenges_controller.EventsHandler - **DECLARES_METHOD** -> gui.game_control.challenges_controller.EventsHandler._getEvents (Runtime class dictionary)
- gui.game_control.challenges_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.challenges_controller.EventManager - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.challenges_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.challenges_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.challenges_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.challenges_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengeItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.restartPrice (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.usedFreeRestarts (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.expireTime (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.difficulty (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.attempts (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.startTime (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.mainRewardType (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.questsIDs (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.allowedCompletions (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengeItem.getTokenID (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.finishTime (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengeItem.iterQuests (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.freeRestartsPerCompletion (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.name (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.challengeType (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.challengeID (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.priority (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.isExpiringSoon (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.isAvailable (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengeItem - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengeItem.isVisited (Runtime property descriptor)
- gui.game_control.challenges_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.challenges_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.challenges_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.challenges_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.challenges_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.challenges_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.challenges_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.challenges_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.challenges_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengeTokenType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.challenges_controller.RestartChallengeProcessor - **INHERITS** -> gui.shared.gui_items.processors.challenges._ChallengesProcessor (Runtime class __bases__)
- gui.game_control.challenges_controller.RestartChallengeProcessor - **DECLARES_METHOD** -> gui.game_control.challenges_controller.RestartChallengeProcessor._successHandler (Runtime class dictionary)
- gui.game_control.challenges_controller.RestartChallengeProcessor - **DECLARES_METHOD** -> gui.game_control.challenges_controller.RestartChallengeProcessor._request (Runtime class dictionary)
- gui.game_control.challenges_controller.RestartChallengeProcessor - **DECLARES_METHOD** -> gui.game_control.challenges_controller.RestartChallengeProcessor._getMessageKey (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.challenges_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.challenges_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.challenges_controller.SimpleNotifier - **DECLARES_METHOD** -> gui.game_control.challenges_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.challenges_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.Money.gold (Runtime property descriptor)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.getShortage (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.replace (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money._setValue (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.apply (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.Money.eventCoin (Runtime property descriptor)
- gui.game_control.challenges_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.Money.equipCoin (Runtime property descriptor)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.iterallitems (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.getNegative (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.toMoneyTuple (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.hasMoney (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.get (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.Money.bpcoin (Runtime property descriptor)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.replaceAll (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.iteritems (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.copy (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.Money.crystal (Runtime property descriptor)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.getPositive (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.toAbs (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.getCurrency (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.isDefined (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.makeMoney (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.isCompound (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.extractMoneyDict (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money._Money__convert (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.isSet (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.Money.currencies (Runtime property descriptor)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.exchange (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.makeFrom (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.isCurrencyDefined (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money._copy (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.toNonNegative (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.toDictsList (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.toSignDict (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.getSetCurrencies (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.Money.credits (Runtime property descriptor)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.items (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.toDict (Runtime class dictionary)
- gui.game_control.challenges_controller.Money - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Money.getSignValue (Runtime class dictionary)
- gui.game_control.challenges_controller.AwardsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.challenges_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.challenges_controller.AwardsManager.finalize (Runtime class dictionary)
- gui.game_control.challenges_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.challenges_controller.AwardsManager.composeVisibleBonuses (Runtime class dictionary)
- gui.game_control.challenges_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.challenges_controller.AwardsManager.init (Runtime class dictionary)
- gui.game_control.challenges_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.challenges_controller.AwardsManager.sortMergeBonuses (Runtime class dictionary)
- gui.game_control.challenges_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.challenges_controller.AwardsManager.sortBonuses (Runtime class dictionary)
- gui.game_control.challenges_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.challenges_controller.AwardsManager.hideInvisible (Runtime class dictionary)
- gui.game_control.challenges_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.challenges_controller.AwardsManager.sortVisibleBonuses (Runtime class dictionary)
- gui.game_control.challenges_controller.AwardsManager - **DECLARES_METHOD** -> gui.game_control.challenges_controller.AwardsManager.composeBonuses (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.IChallengesController.systemConfig (Runtime property descriptor)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.IChallengesController.isEnabled (Runtime property descriptor)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.game_control.challenges_controller.IChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.IChallengesController.getChallenge (Runtime class dictionary)
- gui.game_control.challenges_controller.SurrenderChallengeProcessor - **INHERITS** -> gui.shared.gui_items.processors.challenges._ChallengesProcessor (Runtime class __bases__)
- gui.game_control.challenges_controller.SurrenderChallengeProcessor - **DECLARES_METHOD** -> gui.game_control.challenges_controller.SurrenderChallengeProcessor._successHandler (Runtime class dictionary)
- gui.game_control.challenges_controller.SurrenderChallengeProcessor - **DECLARES_METHOD** -> gui.game_control.challenges_controller.SurrenderChallengeProcessor._request (Runtime class dictionary)
- gui.game_control.challenges_controller.SurrenderChallengeProcessor - **DECLARES_METHOD** -> gui.game_control.challenges_controller.SurrenderChallengeProcessor._getMessageKey (Runtime class dictionary)
- gui.game_control.challenges_controller.ActivateChallengeProcessor - **INHERITS** -> gui.shared.gui_items.processors.challenges._ChallengesProcessor (Runtime class __bases__)
- gui.game_control.challenges_controller.ActivateChallengeProcessor - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ActivateChallengeProcessor._successHandler (Runtime class dictionary)
- gui.game_control.challenges_controller.ActivateChallengeProcessor - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ActivateChallengeProcessor._request (Runtime class dictionary)
- gui.game_control.challenges_controller.ActivateChallengeProcessor - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ActivateChallengeProcessor._getMessageKey (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **INHERITS** -> skeletons.gui.challenges.IChallengesController (Runtime class __bases__)
- gui.game_control.challenges_controller.ChallengesController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.challenges_controller.ChallengesController - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController._getCallbacks (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController._ChallengesController__onChallengesClientUpdated (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.fini (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController._ChallengesController__updateChallengesProgress (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.iterChallenges (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.getTimeToRemindChallengeEnd (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController._ChallengesController__challengesFinishUpdate (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController._ChallengesController__onTokensUpdated (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.restartChallenge (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengesController.isEnabled (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.init (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.getChallenge (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.availableChallenges (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController._ChallengesController__updateTokensInfo (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController._ChallengesController__updateChallengeData (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.activateChallenge (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController._ChallengesController__challengesStartUpdate (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengesController.systemConfig (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController._getEvents (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.onLobbyInited (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengesController.challenges (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController._ChallengesController__getCount (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController._ChallengesController__stop (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_PROPERTY** -> gui.game_control.challenges_controller.ChallengesController.activeChallengeID (Runtime property descriptor)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController.onDisconnected (Runtime class dictionary)
- gui.game_control.challenges_controller.ChallengesController - **DECLARES_METHOD** -> gui.game_control.challenges_controller.ChallengesController._ChallengesController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.challenges_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.challenges_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.challenges_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.challenges_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.challenges_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.challenges_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.challenges_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.challenges_controller.Configs - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.challenges_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.challenges_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.challenges_controller.Event - **DECLARES_METHOD** -> gui.game_control.challenges_controller.Event.clear (Runtime class dictionary)