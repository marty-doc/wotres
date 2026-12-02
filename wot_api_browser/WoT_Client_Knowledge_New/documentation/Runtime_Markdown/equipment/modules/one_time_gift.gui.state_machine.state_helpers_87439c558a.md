# one_time_gift.gui.state_machine.state_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.state_machine.state_helpers
- **Objects:** 46
- **Updated:** 2026-12-02 11:22:15

## Objects

### one_time_gift.gui.state_machine.state_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/state_machine/state_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BranchListType", 
    "IOneTimeGiftController", 
    "absolute_import", 
    "areAdditionalRewardsAvailable", 
    "canReceiveRewards", 
    "dependency", 
    "getAvailabilityError", 
    "isCollectorsCompensationReceived", 
    "isFullListBranchReceived", 
    "isFullListPurchased", 
    "isNewbie", 
    "isNewbieBranchReceived", 
    "isNewbieListPurchased", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.state_helpers.BranchListType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "NEWBIE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.state_helpers.BranchListType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.BranchListType"
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController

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

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.canReceiveBaseOTGRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.canReceiveWDRRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getAvailabilityError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getBranchById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchId, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getHoStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Timers and Scheduling

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getRemindBattlesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getWDRShopCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isAdditionalRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isCollectorsCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isFullListBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isLoginPopupHandled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isPlayerNewbie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isSimplifiedOtg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isWDRBranchCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.onEntryPointClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface

### one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.onViewError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.state_machine.state_helpers.areAdditionalRewardsAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.state_helpers.canReceiveRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.state_machine.state_helpers.getAvailabilityError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.state_helpers.isCollectorsCompensationReceived

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.state_helpers.isFullListBranchReceived

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.state_helpers.isFullListPurchased

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### one_time_gift.gui.state_machine.state_helpers.isNewbie

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.state_helpers.isNewbieBranchReceived

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.state_helpers.isNewbieListPurchased

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

## Relationships

- one_time_gift.gui.state_machine.state_helpers.BranchListType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift.gui.state_machine.state_helpers.BranchListType - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.BranchListType._member_type_ (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.state_helpers.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.state_machine.state_helpers - **IMPORTS** -> typing (Runtime module namespace reference)