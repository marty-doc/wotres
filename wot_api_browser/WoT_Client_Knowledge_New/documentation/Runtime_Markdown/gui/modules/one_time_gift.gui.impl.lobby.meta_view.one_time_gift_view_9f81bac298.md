# one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view
- **Objects:** 190
- **Updated:** 2026-12-02 11:22:12

## Objects

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/meta_view/one_time_gift_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AdditionalRewardsView", 
    "BonusVehiclesRewardView", 
    "BranchRewardView", 
    "BranchSelectionView", 
    "CollectorsCompensationView", 
    "IAppLoader", 
    "IOneTimeGiftController", 
    "IntroView", 
    "LobbyNotificationWindow", 
    "MainViews", 
    "ModeType", 
    "ONE_TIME_GIFT_OVERLAY_SOUND_SPACE", 
    "OTG_LOCK_SOURCE_NAME", 
    "OneTimeGiftView", 
    "OneTimeGiftViewModel", 
    "OneTimeGiftViewWindow", 
    "R", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewKey", 
    "ViewSettings", 
    "WDRCompensationView", 
    "WindowFlags", 
    "absolute_import", 
    "dependency", 
    "g_messengerEvents", 
    "lockNotificationManager", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._AdditionalRewardsView__createBoxRewardsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._AdditionalRewardsView__createOTGEquipmentSetTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._AdditionalRewardsView__createOTGQuestTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._AdditionalRewardsView__getRowsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._AdditionalRewardsView__packBonusModelAndTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._composeRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_REWARD_TYPE", 
    "_setResources", 
    "_setRewards", 
    "viewId"
  ], 
  "bases": [
    "one_time_gift.gui.impl.lobby.awards.branch_reward_view.BranchRewardView"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView._setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView._setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BranchRewardView__canSelectAnotherBranch", 
    "_BranchRewardView__onSAUpdated", 
    "_BranchRewardView__onShopBtnClick", 
    "_BranchRewardView__onWdrCurrencyChange", 
    "_BranchRewardView__update", 
    "_REWARD_TYPE", 
    "_composeRewards", 
    "_getEvents", 
    "_oneTimeGiftController", 
    "_seniorityAwardsCtrl", 
    "_setResources", 
    "_setRewards", 
    "_sortRewards", 
    "viewId"
  ], 
  "bases": [
    "one_time_gift.gui.impl.lobby.awards.base_reward_view.BaseRewardView"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._BranchRewardView__canSelectAnotherBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._BranchRewardView__onSAUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._BranchRewardView__onShopBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._BranchRewardView__onWdrCurrencyChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._BranchRewardView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._composeRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._sortRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_BranchSelectionView__addVehicleToList", 
    "_BranchSelectionView__destroyChildren", 
    "_BranchSelectionView__fillBranches", 
    "_BranchSelectionView__fillBranchesInNation", 
    "_BranchSelectionView__fillVehiclesList", 
    "_BranchSelectionView__initChildren", 
    "_BranchSelectionView__isBranchPurchased", 
    "_BranchSelectionView__isWDRMode", 
    "_BranchSelectionView__itemsCache", 
    "_BranchSelectionView__onConfirm", 
    "_BranchSelectionView__onInfoAction", 
    "_BranchSelectionView__onSettingsChanged", 
    "_BranchSelectionView__oneTimeGiftController", 
    "_BranchSelectionView__registerChild", 
    "_BranchSelectionView__requestOneTimeGift", 
    "_BranchSelectionView__update", 
    "_getEvents", 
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

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__addVehicleToList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehArray, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__destroyChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__fillBranches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchesCollection, collection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__fillBranchesInNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchesInNation, branches)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__fillVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehArray, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__isBranchPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__isWDRMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__onConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__onInfoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, viewComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__requestOneTimeGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView.initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView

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

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView._composeRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView._setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView._setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.canReceiveBaseOTGRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.canReceiveWDRRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getAvailabilityError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getBranchById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchId, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getHoStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Timers and Scheduling

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getRemindBattlesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getWDRShopCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isAdditionalRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isCollectorsCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isFullListBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isLoginPopupHandled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isPlayerNewbie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isSimplifiedOtg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isWDRBranchCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.onEntryPointClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.onViewError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_IntroView__onContinue", 
    "_IntroView__onSettingsChanged", 
    "_IntroView__oneTimeGiftController", 
    "_IntroView__updateViewModel", 
    "_getEvents", 
    "initialize", 
    "viewId", 
    "viewModel"
  ], 
  "bases": [
    "one_time_gift.gui.impl.lobby.meta_view.sub_view_base.SubViewBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView._IntroView__onContinue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView._IntroView__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView._IntroView__updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView.initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.LobbyNotificationWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.LobbyNotificationWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.LobbyNotificationWindow"
}

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.LobbyNotificationWindow.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.LobbyNotificationWindow"
}

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.MainViews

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

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.MainViews._member_type_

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
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.MainViews"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ModeType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BASIC", 
    "WDR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ModeType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ModeType"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ONE_TIME_GIFT_OVERLAY_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OTG_LOCK_SOURCE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift_logic

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_OneTimeGiftView__appLoader", 
    "_OneTimeGiftView__clearSubViews", 
    "_OneTimeGiftView__closeNotificationCenter", 
    "_OneTimeGiftView__createSubViews", 
    "_OneTimeGiftView__oneTimeGiftController", 
    "_OneTimeGiftView__updateSubView", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "switchContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView._OneTimeGiftView__clearSubViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView._OneTimeGiftView__closeNotificationCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView._OneTimeGiftView__createSubViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView._OneTimeGiftView__updateSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView.switchContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "branchSelectionModel", 
    "getBranchSelectionModelType", 
    "getIntroModelType", 
    "getModeType", 
    "getRewardModelType", 
    "getViewType", 
    "introModel", 
    "rewardModel", 
    "setModeType", 
    "setViewType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.branchSelectionModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.getBranchSelectionModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.getIntroModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.getModeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.getRewardModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.introModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.rewardModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.setModeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.setViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_REWARD_TYPE", 
    "_WDRCompensationView__onSAUpdated", 
    "_WDRCompensationView__onShopBtnClick", 
    "_composeRewards", 
    "_getEvents", 
    "_oneTimeGiftController", 
    "_seniorityAwardsCtrl", 
    "_setResources", 
    "_setRewards", 
    "finalize", 
    "initialize", 
    "viewId"
  ], 
  "bases": [
    "one_time_gift.gui.impl.lobby.awards.base_reward_view.BaseRewardView"
  ]
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView._WDRCompensationView__onSAUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView._WDRCompensationView__onShopBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView._composeRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView._setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView._setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView.initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView.viewId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView"
}

**Additional Topics:** Equipment and Consumables

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.lockNotificationManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewFlags - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewFlags.getViewType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView - **INHERITS** -> one_time_gift.gui.impl.lobby.awards.base_reward_view.BaseRewardView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._setRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._BranchRewardView__canSelectAnotherBranch (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._sortRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._BranchRewardView__onWdrCurrencyChange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._composeRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._BranchRewardView__update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._BranchRewardView__onSAUpdated (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._BranchRewardView__onShopBtnClick (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._setResources (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchRewardView.viewId (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.getRewardModelType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.setModeType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.branchSelectionModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.getIntroModelType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.getViewType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.getModeType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.rewardModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.setViewType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.introModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewModel.getBranchSelectionModelType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView - **INHERITS** -> one_time_gift.gui.impl.lobby.awards.base_reward_view.BaseRewardView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView._composeRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView._setRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView._setResources (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.CollectorsCompensationView.viewId (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftViewWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView - **INHERITS** -> one_time_gift.gui.impl.lobby.awards.branch_reward_view.BranchRewardView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView._setRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView._setResources (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BonusVehiclesRewardView.viewId (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView - **INHERITS** -> one_time_gift.gui.impl.lobby.meta_view.sub_view_base.SubViewBase (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView._IntroView__onContinue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView.viewId (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView._IntroView__onSettingsChanged (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView.initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IntroView._IntroView__updateViewModel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ModeType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ModeType - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ModeType._member_type_ (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl._finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.createPopOver (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.createContextMenu (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.createToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView._OneTimeGiftView__clearSubViews (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView._finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView.createToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView._OneTimeGiftView__createSubViews (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView.createToolTipContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView.switchContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView._OneTimeGiftView__closeNotificationCenter (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.OneTimeGiftView._OneTimeGiftView__updateSubView (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView - **INHERITS** -> one_time_gift.gui.impl.lobby.awards.base_reward_view.BaseRewardView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._AdditionalRewardsView__createOTGEquipmentSetTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._setRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView.finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._setResources (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._AdditionalRewardsView__createBoxRewardsTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView.createToolTipContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._AdditionalRewardsView__packBonusModelAndTooltipData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._composeRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._AdditionalRewardsView__getRowsLayout (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView._AdditionalRewardsView__createOTGQuestTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.AdditionalRewardsView.viewId (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView - **INHERITS** -> one_time_gift.gui.impl.lobby.awards.base_reward_view.BaseRewardView (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView._setRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView.finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView._WDRCompensationView__onShopBtnClick (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView._setResources (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView.viewId (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView._WDRCompensationView__onSAUpdated (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView._composeRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView.initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.WDRCompensationView._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **INHERITS** -> one_time_gift.gui.impl.lobby.meta_view.sub_view_base.SubViewBase (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__requestOneTimeGift (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView.getTooltipData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__isWDRMode (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView.finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView.viewId (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__initChildren (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__onInfoAction (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__fillBranchesInNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__onSettingsChanged (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__destroyChildren (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__registerChild (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView.createToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView.initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__fillBranches (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__addVehicleToList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__fillVehiclesList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__onConfirm (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.BranchSelectionView._BranchSelectionView__isBranchPurchased (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view - **IMPORTS** -> typing (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings.layoutID (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings.clear (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings.flags (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings.proxy (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewSettings.model (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.changeSpace (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.createBattle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.attachCursor (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.getAppStateID (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.fini (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.createLobby (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.detachCursor (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.showLobby (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.getSpaceID (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.syncCursor (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.destroyLobby (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.init (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.getApp (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.handleKey (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.IAppLoader.destroyBattle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.MainViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.MainViews - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.MainViews._member_type_ (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.LobbyNotificationWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.LobbyNotificationWindow - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.LobbyNotificationWindow.load (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.LobbyNotificationWindow - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.LobbyNotificationWindow._getParent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.meta_view.one_time_gift_view.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)