# one_time_gift.gui.shared.wdr_reward_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.shared.wdr_reward_helper
- **Objects:** 51
- **Updated:** 2026-12-02 11:22:15

## Objects

### one_time_gift.gui.shared.wdr_reward_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/shared/wdr_reward_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BranchListType", 
    "IOneTimeGiftController", 
    "WDRRewardHelper", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "logging", 
    "otg_event_dispatcher", 
    "otg_processors", 
    "pushOTGErrorNotificationFromCode"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.BranchListType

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

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.BranchListType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.BranchListType"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController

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

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.canReceiveBaseOTGRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.canReceiveWDRRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getAvailabilityError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getBranchById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchId, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getHoStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getRemindBattlesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getWDRShopCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isAdditionalRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isCollectorsCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isFullListBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isLoginPopupHandled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isPlayerNewbie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isSimplifiedOtg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isWDRBranchCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.onEntryPointClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.onViewError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_WDRRewardHelper__exitWDRFlow", 
    "_WDRRewardHelper__onWDRBranchReceived", 
    "_WDRRewardHelper__onWDRBranchRequestError", 
    "_WDRRewardHelper__onWDRBranchSelectionClosed", 
    "_WDRRewardHelper__onWDRCompensationRequestError", 
    "_WDRRewardHelper__onWDRCompensationScreenClosed", 
    "_WDRRewardHelper__otgCtrl", 
    "_WDRRewardHelper__processWDRBranchSelection", 
    "_WDRRewardHelper__processWDRCompensation", 
    "_WDRRewardHelper__requestWDRCompensation", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__exitWDRFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRBranchRequestError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRBranchSelectionClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRCompensationRequestError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRCompensationScreenClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__processWDRBranchSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__processWDRCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__requestWDRCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper.process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### one_time_gift.gui.shared.wdr_reward_helper.pushOTGErrorNotificationFromCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (errStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

## Relationships

- one_time_gift.gui.shared.wdr_reward_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__processWDRBranchSelection (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__exitWDRFlow (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__requestWDRCompensation (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper.process (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__processWDRCompensation (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRCompensationRequestError (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRCompensationScreenClosed (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRBranchRequestError (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.WDRRewardHelper._WDRRewardHelper__onWDRBranchSelectionClosed (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.BranchListType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift.gui.shared.wdr_reward_helper.BranchListType - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.BranchListType._member_type_ (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.shared.wdr_reward_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.wdr_reward_helper.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.shared.wdr_reward_helper - **IMPORTS** -> one_time_gift.gui.shared.event_dispatcher (Runtime module namespace reference)
- one_time_gift.gui.shared.wdr_reward_helper - **IMPORTS** -> one_time_gift.gui.shared.processors (Runtime module namespace reference)