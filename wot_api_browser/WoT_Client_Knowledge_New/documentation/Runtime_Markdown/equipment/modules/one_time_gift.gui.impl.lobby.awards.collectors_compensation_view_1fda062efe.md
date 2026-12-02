# one_time_gift.gui.impl.lobby.awards.collectors_compensation_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.impl.lobby.awards.collectors_compensation_view
- **Objects:** 59
- **Updated:** 2026-12-02 11:22:11

## Objects

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/awards/collectors_compensation_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseRewardView", 
    "CollectorsCompensationView", 
    "IOneTimeGiftController", 
    "MainViews", 
    "R", 
    "RewardType", 
    "absolute_import", 
    "composeBonuses", 
    "dependency", 
    "getOTGMixedRewardsBonusPacker", 
    "packBonusModelAndTooltipData"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_REWARD_TYPE", 
    "_composeRewards", 
    "_getEvents", 
    "_setResources", 
    "_setRewards", 
    "createToolTip", 
    "finalize", 
    "getTooltipData", 
    "initialize", 
    "viewId", 
    "viewModel"
  ], 
  "bases": [
    "one_time_gift.gui.impl.lobby.meta_view.sub_view_base.SubViewBase"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView._composeRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView._setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView"
}

**Additional Topics:** User Interface, Resources and Configuration, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView._setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView.initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CollectorsCompensationView__oneTimeGiftController", 
    "_REWARD_TYPE", 
    "_composeRewards", 
    "_setResources", 
    "_setRewards", 
    "viewId"
  ], 
  "bases": [
    "one_time_gift.gui.impl.lobby.awards.base_reward_view.BaseRewardView"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView._composeRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView._setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView"
}

**Additional Topics:** User Interface, Resources and Configuration

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView._setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView"
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController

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

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.canReceiveBaseOTGRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.canReceiveWDRRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getAvailabilityError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getBranchById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchId, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Resources and Configuration

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getHoStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication, Timers and Scheduling

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getRemindBattlesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getWDRShopCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isAdditionalRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isCollectorsCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isFullListBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isLoginPopupHandled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isPlayerNewbie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isSimplifiedOtg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isWDRBranchCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.onEntryPointClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.onViewError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.MainViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ADDITIONAL_REWARD", 
    "BRANCH_REWARD", 
    "BRANCH_SELECTION", 
    "COLLECTORS_COMPENSATION_REWARD", 
    "INTRO", 
    "PREMIUM_VEHICLES_REWARD", 
    "WDR_REWARD_COMPENSATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.MainViews._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.MainViews"
}

**Additional Topics:** User Interface, Localization and Text

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, XML and Game Configuration, Resources and Configuration

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.RewardType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ADDITIONAL_REWARD", 
    "BONUS_VEHICLES_REWARD", 
    "BRANCH_REWARD", 
    "COLLECTORS_COMPENSATION_REWARD", 
    "WDR_COMPENSATION", 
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

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.RewardType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.RewardType"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.composeBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.getOTGMixedRewardsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

## Relationships

- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView - **INHERITS** -> one_time_gift.gui.impl.lobby.meta_view.sub_view_base.SubViewBase (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView.getTooltipData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView._setRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView.finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView.createToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView._setResources (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView.viewId (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView._composeRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.BaseRewardView.initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.RewardType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.RewardType - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.RewardType._member_type_ (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView - **INHERITS** -> one_time_gift.gui.impl.lobby.awards.base_reward_view.BaseRewardView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView._composeRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView._setRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView._setResources (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.CollectorsCompensationView.viewId (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.MainViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.MainViews - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.collectors_compensation_view.MainViews._member_type_ (Runtime class dictionary)