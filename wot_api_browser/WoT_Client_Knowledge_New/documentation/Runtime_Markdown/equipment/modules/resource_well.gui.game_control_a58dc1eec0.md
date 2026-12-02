# resource_well.gui.game_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.gui.game_control
- **Objects:** 86
- **Updated:** 2026-12-02 11:22:35

## Objects

### resource_well.gui.game_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/game_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IResourceWellController", 
    "ResourceWellController", 
    "absolute_import", 
    "award_controller_handlers", 
    "registerGameControllers", 
    "registerResourceWellController", 
    "resource_well_controller"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### resource_well.gui.game_control.IResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Progression and Economy

### resource_well.gui.game_control.IResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.IResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### resource_well.gui.game_control.IResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### resource_well.gui.game_control.ResourceWellController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "_ResourceWellController__clear", 
    "_ResourceWellController__clearNumberRequesters", 
    "_ResourceWellController__createConfig", 
    "_ResourceWellController__getInitialRemainingValues", 
    "_ResourceWellController__getRegularRewardLeftCount", 
    "_ResourceWellController__getSerialRewardLeftCount", 
    "_ResourceWellController__getTimeLeft", 
    "_ResourceWellController__initNumberRequesters", 
    "_ResourceWellController__itemsCache", 
    "_ResourceWellController__lobbyContext", 
    "_ResourceWellController__onClientUpdated", 
    "_ResourceWellController__onEventStateChange", 
    "_ResourceWellController__onEventUpdated", 
    "_ResourceWellController__onInventoryUpdated", 
    "_ResourceWellController__onRequesterUpdated", 
    "_ResourceWellController__onServerSettingsChanged", 
    "_ResourceWellController__onTokensUpdated", 
    "_ResourceWellController__setNumberInitialValues", 
    "_ResourceWellController__stop", 
    "_ResourceWellController__validateNumberRequesters", 
    "_getCallbacks", 
    "_getEvents", 
    "config", 
    "fini", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "init", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.resource_well.IResourceWellController", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__clearNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__createConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__getInitialRemainingValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__getRegularRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__getSerialRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__initNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onEventStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onEventUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onInventoryUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onRequesterUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Entities and Components, User Interface

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__setNumberInitialValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController._ResourceWellController__validateNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### resource_well.gui.game_control.ResourceWellController._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### resource_well.gui.game_control.ResourceWellController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### resource_well.gui.game_control.ResourceWellController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Progression and Economy

### resource_well.gui.game_control.ResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.ResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### resource_well.gui.game_control.ResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.game_control.ResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### resource_well.gui.game_control.registerGameControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (controllersList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### resource_well.gui.game_control.registerResourceWellController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

## Relationships

- resource_well.gui.game_control - **IMPORTS** -> resource_well.gui.game_control.resource_well_controller (Runtime module namespace reference)
- resource_well.gui.game_control - **IMPORTS** -> resource_well.gui.game_control.award_controller_handlers (Runtime module namespace reference)
- resource_well.gui.game_control.ResourceWellController - **INHERITS** -> skeletons.gui.resource_well.IResourceWellController (Runtime class __bases__)
- resource_well.gui.game_control.ResourceWellController - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__getInitialRemainingValues (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._getCallbacks (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.fini (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__onRequesterUpdated (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__getTimeLeft (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__onClientUpdated (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__onTokensUpdated (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.onLobbyInited (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__onInventoryUpdated (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.init (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__getSerialRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__clearNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__getRegularRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__stop (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__onEventUpdated (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__clear (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_PROPERTY** -> resource_well.gui.game_control.ResourceWellController.config (Runtime property descriptor)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__onServerSettingsChanged (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__validateNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.onDisconnected (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__createConfig (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__setNumberInitialValues (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__initNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._ResourceWellController__onEventStateChange (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.onAvatarBecomePlayer (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController._getEvents (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.game_control.ResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.ResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_PROPERTY** -> resource_well.gui.game_control.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.game_control.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.game_control.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)