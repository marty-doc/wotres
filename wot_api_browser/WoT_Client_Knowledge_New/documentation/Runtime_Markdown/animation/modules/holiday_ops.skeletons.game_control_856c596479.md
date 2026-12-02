# holiday_ops.skeletons.game_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/holiday_ops.skeletons.game_control
- **Objects:** 148
- **Updated:** 2026-12-02 11:19:52

## Objects

### holiday_ops.skeletons.game_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/skeletons/game_control.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ICelebrityController", 
    "ICelebritySceneController", 
    "IFestivityController", 
    "IFriendServiceController", 
    "IGFNotificationsController", 
    "IGameController", 
    "IGiftMachineController", 
    "IHolidayOpsController", 
    "IHolidayOpsTriggerHintsController", 
    "IHolidayOpsTutorialController", 
    "absolute_import", 
    "adisp_async", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.skeletons.game_control.ICelebrityController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "doActionByCelebActionToken", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onCelebActionTokenUpdated", 
    "onCelebCompletedTokensUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.ICelebrityController.doActionByCelebActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.ICelebrityController.getAllReceivedTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.ICelebrityController.getAllTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.ICelebrityController.getCompletedGuestQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.ICelebrityController.isGuestQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.ICelebrityController.isGuestQuestsCompletedFully

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebrityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.ICelebritySceneController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.ICelebritySceneController.completedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.ICelebritySceneController.completedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.ICelebritySceneController.fullyCompletedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.ICelebritySceneController.fullyCompletedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.ICelebritySceneController.hasNewCompletedQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.ICelebritySceneController.isChallengeCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.ICelebritySceneController.isInChallengeView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.skeletons.game_control.ICelebritySceneController.marathonQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.ICelebritySceneController.onEnterChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.ICelebritySceneController.onExitChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.ICelebritySceneController.quests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.ICelebritySceneController.questsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.ICelebritySceneController.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IFestivityController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isEnabled", 
    "onStateChanged", 
    "serverSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IFestivityController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFestivityController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IFriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.skeletons.game_control.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IGFNotificationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onBattleQueueStateUpdated", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IGFNotificationsController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGFNotificationsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IGameController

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

### holiday_ops.skeletons.game_control.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### holiday_ops.skeletons.game_control.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### holiday_ops.skeletons.game_control.IGiftMachineController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "canApplyCoin", 
    "canRedButtonPress", 
    "canSkipAnim", 
    "getLootListInfo", 
    "goToBuyState", 
    "isBuyCoinVisited", 
    "isBuyingCoinsAvailable", 
    "isEnable", 
    "isGiftMachineBusy", 
    "machineState", 
    "onBuyStateChanged", 
    "onGoToBuyTokens", 
    "onLootListInfoUpdated", 
    "onLootListInfoWindowStateChanged", 
    "onRedButtonPress", 
    "onRedButtonStateChanged", 
    "onSkipAnimStateChanged", 
    "setInRequestState", 
    "setMachineState", 
    "updateGiftMachineBusyStatus"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGiftMachineController.canApplyCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGiftMachineController.canRedButtonPress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGiftMachineController.canSkipAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGiftMachineController.getLootListInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGiftMachineController.goToBuyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGiftMachineController.isBuyCoinVisited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGiftMachineController.isBuyingCoinsAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGiftMachineController.isEnable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGiftMachineController.isGiftMachineBusy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGiftMachineController.machineState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGiftMachineController.setInRequestState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInRequest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.IGiftMachineController.setMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IGiftMachineController.updateGiftMachineBusyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBusy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IGiftMachineController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.skeletons.game_control.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.skeletons.game_control.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.skeletons.game_control.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.skeletons.game_control.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.skeletons.game_control.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.skeletons.game_control.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.skeletons.game_control.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.skeletons.game_control.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.skeletons.game_control.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.skeletons.game_control.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.skeletons.game_control.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.skeletons.game_control.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.skeletons.game_control.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.skeletons.game_control.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.skeletons.game_control.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.skeletons.game_control.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.skeletons.game_control.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.skeletons.game_control.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "checkForGuestARequirements", 
    "checkForMarketplaceRequirements", 
    "checkForTournamentRequirements", 
    "getActiveMenuTabs", 
    "hide", 
    "onStateChanged", 
    "setActiveSidebarTabs", 
    "triggerHintsState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.checkForGuestARequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.checkForTournamentRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.getActiveMenuTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.setActiveSidebarTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, menuName, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.triggerHintsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "canStartTutorial", 
    "inProgress", 
    "markNameSelected", 
    "moveCameraToOverview", 
    "moveCameraToTop", 
    "onFlybyFinished", 
    "onIntroEnd", 
    "resetCameraToObject", 
    "startIntro"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.canStartTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.inProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.markNameSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.moveCameraToOverview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.moveCameraToTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.resetCameraToObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.startIntro

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.skeletons.game_control.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- holiday_ops.skeletons.game_control.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IGameController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGameController.onLobbyStarted (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGameController.fini (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGameController.init (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGameController.onConnected (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGameController.onServerReplayExiting (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGameController.onDisconnected (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGameController.onServerReplayEntering (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGameController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGameController.onLobbyInited (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFestivityController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IFestivityController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFestivityController.isEnabled (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGiftMachineController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IGiftMachineController.isBuyingCoinsAvailable (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IGiftMachineController.canRedButtonPress (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGiftMachineController.setMachineState (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IGiftMachineController.isEnable (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IGiftMachineController.isGiftMachineBusy (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGiftMachineController.getLootListInfo (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IGiftMachineController.machineState (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGiftMachineController.setInRequestState (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IGiftMachineController.canSkipAnim (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGiftMachineController.goToBuyState (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IGiftMachineController.canApplyCoin (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGiftMachineController.updateGiftMachineBusyStatus (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IGiftMachineController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IGiftMachineController.isBuyCoinVisited (Runtime property descriptor)
- holiday_ops.skeletons.game_control - **IMPORTS** -> wg_async (Runtime module namespace reference)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebrityController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.skeletons.game_control.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.skeletons.game_control - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.skeletons.game_control.IGFNotificationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IGFNotificationsController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IGFNotificationsController.selectRandomBattle (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.resetCameraToObject (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.markNameSelected (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.moveCameraToOverview (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.canStartTutorial (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.startIntro (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.moveCameraToTop (Runtime class dictionary)
- holiday_ops.skeletons.game_control.IHolidayOpsTutorialController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.IHolidayOpsTutorialController.inProgress (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.skeletons.game_control.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.skeletons.game_control.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.skeletons.game_control.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)