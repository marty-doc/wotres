# one_time_gift.gui.impl.lobby.awards.additional_rewards_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.impl.lobby.awards.additional_rewards_view
- **Objects:** 142
- **Updated:** 2026-12-02 11:22:11

## Objects

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/awards/additional_rewards_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "AdditionalRewardsView", 
    "BaseRewardView", 
    "DEFAULT_FIRST_ROW_COUNT", 
    "DEFAULT_SECOND_ROW_COUNT", 
    "IOneTimeGiftController", 
    "MainViews", 
    "OTGEquipmentSetTooltipView", 
    "OTGQuestTooltipView", 
    "OneTimeGiftItemBonusUIPacker", 
    "R", 
    "RewardType", 
    "SimpleBonus", 
    "VehiclesBonus", 
    "_getShownRewardsCount", 
    "absolute_import", 
    "composeBonuses", 
    "dependency", 
    "getOTGMixedRewardsBonusPacker"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_AdditionalRewardsView__createBoxRewardsTooltip", 
    "_AdditionalRewardsView__createOTGEquipmentSetTooltip", 
    "_AdditionalRewardsView__createOTGQuestTooltip", 
    "_AdditionalRewardsView__getRowsLayout", 
    "_AdditionalRewardsView__packBonusModelAndTooltipData", 
    "_REWARD_TYPE", 
    "_composeRewards", 
    "_oneTimeGiftController", 
    "_setResources", 
    "_setRewards", 
    "createToolTipContent", 
    "finalize", 
    "viewId"
  ], 
  "bases": [
    "one_time_gift.gui.impl.lobby.awards.base_reward_view.BaseRewardView"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._AdditionalRewardsView__createBoxRewardsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._AdditionalRewardsView__createOTGEquipmentSetTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._AdditionalRewardsView__createOTGQuestTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._AdditionalRewardsView__getRowsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._AdditionalRewardsView__packBonusModelAndTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._composeRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView"
}

**Additional Topics:** User Interface, Resources and Configuration, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView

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

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView._composeRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView._setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView"
}

**Additional Topics:** User Interface, Resources and Configuration, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView._setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView.initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.DEFAULT_FIRST_ROW_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.DEFAULT_SECOND_ROW_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController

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

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.canReceiveBaseOTGRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.canReceiveWDRRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getAvailabilityError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getBranchById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchId, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy, Resources and Configuration

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getHoStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy, Social Features and Communication

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy, Social Features and Communication

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getRemindBattlesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getWDRShopCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isAdditionalRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy, Store and Purchases

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isCollectorsCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isFullListBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isLoginPopupHandled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isPlayerNewbie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isSimplifiedOtg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isWDRBranchCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.onEntryPointClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.onViewError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.MainViews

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

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.MainViews._member_type_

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
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.MainViews"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGEquipmentSetTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getHeader"
  ], 
  "bases": [
    "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGEquipmentSetTooltipView._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGEquipmentSetTooltipView"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGQuestTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_OTGQuestTooltipView__eventsCache", 
    "_OTGQuestTooltipView__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGQuestTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requiredToken, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGQuestTooltipView"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGQuestTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGQuestTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OneTimeGiftItemBonusUIPacker__filterBonusItems", 
    "_OneTimeGiftItemBonusUIPacker__packEquipmentSet", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker._OneTimeGiftItemBonusUIPacker__filterBonusItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, filter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker._OneTimeGiftItemBonusUIPacker__packEquipmentSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker.packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Progression and Economy, Resources and Configuration

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.RewardType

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

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.RewardType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.RewardType"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_SimpleBonus__getCommonAwardsVOs", 
    "_format", 
    "_getWrappedBonusList", 
    "carouselFormat", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getCompensationReason", 
    "getContext", 
    "getDescription", 
    "getIcon", 
    "getIconBySize", 
    "getIconLabel", 
    "getIconResource", 
    "getLightViewModelData", 
    "getList", 
    "getName", 
    "getTooltip", 
    "getTooltipData", 
    "getTooltipIcon", 
    "getValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "hasIconFormat", 
    "isCompensation", 
    "isEqual", 
    "isShowInGUI", 
    "itemsCache", 
    "setValue", 
    "updateContext", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.carouselFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getCompensationReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getIconResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getWrappedEpicBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.isCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.updateContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Crew and Skills, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view._getShownRewardsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardsCount, layoutTotalCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.composeBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### one_time_gift.gui.impl.lobby.awards.additional_rewards_view.getOTGMixedRewardsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.formattedList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.updateContext (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getTooltipData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getDescription (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.hasIconFormat (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getIconLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus._format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.isShowInGUI (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.setValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getCompensationReason (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getContext (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getIconResource (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.isCompensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.formatValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.carouselFormat (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.isEqual (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.SimpleBonus.getIconBySize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGQuestTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGQuestTooltipView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGQuestTooltipView.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGQuestTooltipView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGQuestTooltipView._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker.packSingleBonus (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker._OneTimeGiftItemBonusUIPacker__packEquipmentSet (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker._OneTimeGiftItemBonusUIPacker__filterBonusItems (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OneTimeGiftItemBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView - **INHERITS** -> one_time_gift.gui.impl.lobby.awards.base_reward_view.BaseRewardView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._AdditionalRewardsView__createOTGEquipmentSetTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._setRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView.finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._setResources (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._AdditionalRewardsView__createBoxRewardsTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView.createToolTipContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._AdditionalRewardsView__packBonusModelAndTooltipData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._composeRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._AdditionalRewardsView__getRowsLayout (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView._AdditionalRewardsView__createOTGQuestTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsView.viewId (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGEquipmentSetTooltipView - **INHERITS** -> gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGEquipmentSetTooltipView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.OTGEquipmentSetTooltipView._getHeader (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.RewardType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.RewardType - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.RewardType._member_type_ (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.formattedList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.formatValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getIconLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getRentCycle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getRentWins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getRentSeason (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getVehicles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.compensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getRentDays (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getRentBattles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getRentInfo (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.MainViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.MainViews - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.MainViews._member_type_ (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView - **INHERITS** -> one_time_gift.gui.impl.lobby.meta_view.sub_view_base.SubViewBase (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView.getTooltipData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView._setRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView.finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView.createToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView._setResources (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView.viewId (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView._composeRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.awards.additional_rewards_view.BaseRewardView.initialize (Runtime class dictionary)