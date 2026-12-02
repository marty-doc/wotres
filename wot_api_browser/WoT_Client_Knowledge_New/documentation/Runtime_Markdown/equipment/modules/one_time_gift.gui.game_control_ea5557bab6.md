# one_time_gift.gui.game_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.game_control
- **Objects:** 102
- **Updated:** 2026-12-02 11:22:09

## Objects

### one_time_gift.gui.game_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/game_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IOneTimeGiftController", 
    "OneTimeGiftController", 
    "absolute_import", 
    "one_time_gift_controller", 
    "registerGameControllers", 
    "registerOneTimeGiftController"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onBattleResultsCountIncrease", 
    "onEntryPointClicked", 
    "onEntryPointUpdated", 
    "onPlayerOTGStatusChanged", 
    "onRewardNotificationUpdate", 
    "onSettingsChanged", 
    "onShowInfoClicked", 
    "onViewError"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.canReceiveBaseOTGRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.game_control.IOneTimeGiftController.canReceiveWDRRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.game_control.IOneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.getAvailabilityError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.getBranchById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchId, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### one_time_gift.gui.game_control.IOneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.getHoStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Timers and Scheduling

### one_time_gift.gui.game_control.IOneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.IOneTimeGiftController.getRemindBattlesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.getWDRShopCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### one_time_gift.gui.game_control.IOneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isAdditionalRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.game_control.IOneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### one_time_gift.gui.game_control.IOneTimeGiftController.isCollectorsCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isFullListBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isLoginPopupHandled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isPlayerNewbie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isSimplifiedOtg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isWDRBranchCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.isWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.onEntryPointClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.IOneTimeGiftController.onViewError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.game_control.OneTimeGiftController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "_OneTimeGiftController__areBaseRewardsReceived", 
    "_OneTimeGiftController__areWDRRewardsReceived", 
    "_OneTimeGiftController__c11nService", 
    "_OneTimeGiftController__getAccountCreationTime", 
    "_OneTimeGiftController__getBranchSets", 
    "_OneTimeGiftController__getBranches", 
    "_OneTimeGiftController__getEntryPointTimerDelta", 
    "_OneTimeGiftController__getRewardNotificationDelta", 
    "_OneTimeGiftController__groupAndSortBranches", 
    "_OneTimeGiftController__hasOTGToken", 
    "_OneTimeGiftController__isCustomizationState", 
    "_OneTimeGiftController__itemsCache", 
    "_OneTimeGiftController__lobbyContext", 
    "_OneTimeGiftController__onC11nVisibilityChanged", 
    "_OneTimeGiftController__onChatMessageReceived", 
    "_OneTimeGiftController__onServerSettingsChanged", 
    "_OneTimeGiftController__onTokensUpdated", 
    "_OneTimeGiftController__readBranchesFromConfig", 
    "_OneTimeGiftController__resetTimer", 
    "_OneTimeGiftController__seniorityAwardsCtrl", 
    "_OneTimeGiftController__settingsCore", 
    "_OneTimeGiftController__startStateMachine", 
    "_OneTimeGiftController__timerUpdate", 
    "_OneTimeGiftController__updateOTGSettings", 
    "_OneTimeGiftController__validateBranchToReceive", 
    "_getCallbacks", 
    "_getEvents", 
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "fini", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "init", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "onEntryPointClicked", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "onShowInfoClicked", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerStateChanged", 
    "onViewError"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "one_time_gift.skeletons.gui.game_control.IOneTimeGiftController", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__areBaseRewardsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__areWDRRewardsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getAccountCreationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getBranchSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getBranches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getEntryPointTimerDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getRewardNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__groupAndSortBranches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (branches)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__hasOTGToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (mapping)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__isCustomizationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onC11nVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onChatMessageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__readBranchesFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__resetTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__startStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__timerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__updateOTGSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__validateBranchToReceive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation

### one_time_gift.gui.game_control.OneTimeGiftController._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.canReceiveBaseOTGRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.game_control.OneTimeGiftController.canReceiveWDRRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.game_control.OneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.getAvailabilityError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.getBranchById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchId, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### one_time_gift.gui.game_control.OneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.getHoStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Timers and Scheduling

### one_time_gift.gui.game_control.OneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### one_time_gift.gui.game_control.OneTimeGiftController.getRemindBattlesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.getWDRShopCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### one_time_gift.gui.game_control.OneTimeGiftController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isAdditionalRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.game_control.OneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### one_time_gift.gui.game_control.OneTimeGiftController.isCollectorsCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isFullListBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isLoginPopupHandled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isPlayerNewbie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isSimplifiedOtg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isWDRBranchCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.isWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.onEntryPointClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.OneTimeGiftController.onViewError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.game_control.OneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.game_control.registerGameControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (controllersList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.game_control.registerOneTimeGiftController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- one_time_gift.gui.game_control - **IMPORTS** -> one_time_gift.gui.game_control.one_time_gift_controller (Runtime module namespace reference)
- one_time_gift.gui.game_control.IOneTimeGiftController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.game_control.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- one_time_gift.gui.game_control.OneTimeGiftController - **INHERITS** -> one_time_gift.skeletons.gui.game_control.IOneTimeGiftController (Runtime class __bases__)
- one_time_gift.gui.game_control.OneTimeGiftController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- one_time_gift.gui.game_control.OneTimeGiftController - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.OneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._getCallbacks (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__resetTimer (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.OneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.fini (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.onAccountBecomePlayer (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__updateOTGSettings (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.OneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__startStateMachine (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getEntryPointTimerDelta (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getRewardNotificationDelta (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__areBaseRewardsReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onC11nVisibilityChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.onDisconnected (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onServerSettingsChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onChatMessageReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__groupAndSortBranches (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.init (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__validateBranchToReceive (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.onUnitPlayerRemoved (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.OneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__isCustomizationState (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__timerUpdate (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getAccountCreationTime (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getBranchSets (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__readBranchesFromConfig (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.onPrbEntitySwitched (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__onTokensUpdated (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.OneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.onUnitPlayerStateChanged (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.onAccountBecomeNonPlayer (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._getEvents (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__getBranches (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.onLobbyInited (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__hasOTGToken (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.OneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController._OneTimeGiftController__areWDRRewardsReceived (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.game_control.OneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.game_control.OneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.game_control.OneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)