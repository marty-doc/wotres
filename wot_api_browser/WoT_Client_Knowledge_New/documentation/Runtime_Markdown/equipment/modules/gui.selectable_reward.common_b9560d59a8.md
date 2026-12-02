# gui.selectable_reward.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.selectable_reward.common
- **Objects:** 218
- **Updated:** 2026-12-02 11:15:59

## Objects

### gui.selectable_reward.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/selectable_reward/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BattleMattersOfferProcessor", 
    "BattleMattersSelectableRewardManager", 
    "BattlePassSelectableRewardManager", 
    "EpicSelectableRewardManager", 
    "FEATURE_TO_PREFIX", 
    "Features", 
    "IBattleMattersController", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "IWinbackController", 
    "OfferEventData", 
    "OfferGift", 
    "RankedSelectableRewardManager", 
    "ReceiveMultipleOfferGiftsProcessor", 
    "ReceiveOfferGiftProcessor", 
    "SelectableBonus", 
    "SelectableRewardManager", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipData", 
    "WinbackMultipleOfferProcessor", 
    "WinbackSelectableRewardManager", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "first", 
    "logging", 
    "makeError", 
    "partial", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.BattleMattersOfferProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattleMattersOfferProcessor__systemMessages", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Progression and Economy

### gui.selectable_reward.common.BattleMattersOfferProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.BattleMattersOfferProcessor"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Platform and System Integration

### gui.selectable_reward.common.BattleMattersSelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SINGLE_GIFT_PROCESSOR", 
    "_battleMattersController", 
    "getBonusOffer", 
    "getTabTooltipData", 
    "isFeatureReward"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.selectable_reward.common.BattleMattersSelectableRewardManager._SINGLE_GIFT_PROCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.BattleMattersSelectableRewardManager"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Progression and Economy

### gui.selectable_reward.common.BattleMattersSelectableRewardManager.getBonusOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.BattleMattersSelectableRewardManager"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.BattleMattersSelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.BattleMattersSelectableRewardManager"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.selectable_reward.common.BattleMattersSelectableRewardManager.isFeatureReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.BattleMattersSelectableRewardManager"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.selectable_reward.common.BattlePassSelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEATURE", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.selectable_reward.common.BattlePassSelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.BattlePassSelectableRewardManager"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.selectable_reward.common.EpicSelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_FEATURE", 
    "getSelectableBonuses", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.EpicSelectableRewardManager.getSelectableBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.EpicSelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.EpicSelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.EpicSelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.Features

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_PASS", 
    "EPIC", 
    "RANKED", 
    "UNDEFINED", 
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

### gui.selectable_reward.common.Features._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.Features"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, User Interface

### gui.selectable_reward.common.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.selectable_reward.common.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Progression and Economy

### gui.selectable_reward.common.IItemsCache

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

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.selectable_reward.common.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.selectable_reward.common.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy, Resources and Configuration

### gui.selectable_reward.common.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IWinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.selectable_reward.common.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.selectable_reward.common.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### gui.selectable_reward.common.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.selectable_reward.common.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### gui.selectable_reward.common.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.selectable_reward.common.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.selectable_reward.common.OfferEventData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_data", 
    "_id", 
    "_itemsCache", 
    "_langCode", 
    "_offersProvider", 
    "_receivedGifts", 
    "_tokensCache", 
    "availableGifts", 
    "availableGiftsCount", 
    "availableTokens", 
    "cdnBannerLogoPath", 
    "cdnGiftsBackgroundPath", 
    "cdnGiftsTokenImgPath", 
    "cdnLocFilePath", 
    "cdnLogoPath", 
    "cdnSignBigImgPath", 
    "cdnSignSmallImgPath", 
    "clicksCount", 
    "expiration", 
    "getAllGifts", 
    "getFinishTime", 
    "getFinishTimeLeft", 
    "getFirstGift", 
    "getGift", 
    "getGiftAvailableCount", 
    "giftToken", 
    "giftTokenCount", 
    "id", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isOutOfDate", 
    "isOutOfLimit", 
    "priority", 
    "showBanner", 
    "showInGUI", 
    "showPrice", 
    "showWhenZeroCurrency", 
    "token"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData._receivedGifts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData._tokensCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.availableGifts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.availableGiftsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.availableTokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.cdnBannerLogoPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Progression and Economy

### gui.selectable_reward.common.OfferEventData.cdnGiftsBackgroundPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Progression and Economy

### gui.selectable_reward.common.OfferEventData.cdnGiftsTokenImgPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Progression and Economy

### gui.selectable_reward.common.OfferEventData.cdnLocFilePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Progression and Economy

### gui.selectable_reward.common.OfferEventData.cdnLogoPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Progression and Economy

### gui.selectable_reward.common.OfferEventData.cdnSignBigImgPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Progression and Economy

### gui.selectable_reward.common.OfferEventData.cdnSignSmallImgPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface, Progression and Economy

### gui.selectable_reward.common.OfferEventData.clicksCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.expiration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.getAllGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.getFinishTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.getFirstGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.getGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, giftID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.getGiftAvailableCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, giftID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.giftToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.giftTokenCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.isOfferAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.isOfferUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.isOutOfDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.isOutOfLimit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.priority

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.showBanner

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.showInGUI

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.showPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferEventData.showWhenZeroCurrency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Progression and Economy, Events and Handlers, User Interface, Store and Purchases

### gui.selectable_reward.common.OfferEventData.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_langCode", 
    "bonus", 
    "bonusType", 
    "bonuses", 
    "buttonLabel", 
    "cdnIconPath", 
    "cdnImagePath", 
    "cdnLocFilePath", 
    "description", 
    "fromCdn", 
    "giftCount", 
    "highlight", 
    "icon", 
    "id", 
    "inventoryCount", 
    "isDisabled", 
    "isVehicle", 
    "isWithSlotBonus", 
    "limit", 
    "nationFlag", 
    "price", 
    "rawBonuses", 
    "rentType", 
    "rentValue", 
    "title"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.bonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.bonusType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.buttonLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.cdnIconPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.cdnImagePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.cdnLocFilePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.fromCdn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.giftCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.highlight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.isVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.selectable_reward.common.OfferGift.isWithSlotBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.nationFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.rawBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.rentType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.rentValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.OfferGift.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.RankedSelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEATURE", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.selectable_reward.common.RankedSelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.RankedSelectableRewardManager"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ERROR_CODE_MULTI_ERROR", 
    "ERROR_DEFAULT_KEY", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.selectable_reward.common.ReceiveOfferGiftProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.ReceiveOfferGiftProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.ReceiveOfferGiftProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.selectable_reward.common.ReceiveOfferGiftProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.ReceiveOfferGiftProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.selectable_reward.common.ReceiveOfferGiftProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.ReceiveOfferGiftProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.selectable_reward.common.SelectableBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "formatValue", 
    "getLightViewModelData", 
    "getType", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableBonus"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.selectable_reward.common.SelectableBonus.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableBonus"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_FEATURE", 
    "_MULTIPLE_GIFT_PROCESSOR", 
    "_SINGLE_GIFT_PROCESSOR", 
    "_SelectableRewardManager__isAvailableBonus", 
    "_SelectableRewardManager__itemsCache", 
    "_SelectableRewardManager__offersDataProvider", 
    "_getBonusOffer", 
    "_getBonusOfferToken", 
    "_getFeatureTokens", 
    "_getGiftTokenFromOffer", 
    "_iterAvailableTokens", 
    "_packTokenData", 
    "chooseReward", 
    "chooseRewards", 
    "defaultGiftExtractor", 
    "getAvailableSelectableBonuses", 
    "getBonusOptions", 
    "getBonusReceivedOptions", 
    "getRemainedChoices", 
    "getRemainedChoicesForFeature", 
    "getSelectableBonuses", 
    "getTabTooltipData", 
    "giftBonusesExtractor", 
    "giftRawBonusesExtractor", 
    "isFeatureReward"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager._MULTIPLE_GIFT_PROCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager._SINGLE_GIFT_PROCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager._SelectableRewardManager__isAvailableBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager._getBonusOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.SelectableRewardManager._getBonusOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.SelectableRewardManager._getFeatureTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager._getGiftTokenFromOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.SelectableRewardManager._iterAvailableTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager._packTokenData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.chooseReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.chooseRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.defaultGiftExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (gift, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.getAvailableSelectableBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.getBonusOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.getBonusReceivedOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.getRemainedChoices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.getRemainedChoicesForFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.getSelectableBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.giftBonusesExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (gift, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.giftRawBonusesExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (gift, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.SelectableRewardManager.isFeatureReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.WinbackMultipleOfferProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_WinbackMultipleOfferProcessor__systemMessages", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.WinbackMultipleOfferProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.WinbackMultipleOfferProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### gui.selectable_reward.common.WinbackSelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_MULTIPLE_GIFT_PROCESSOR", 
    "_winbackController", 
    "getBonusOffer", 
    "getFirstOfferGift", 
    "getRawBonusOptions", 
    "isFeatureReward"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.WinbackSelectableRewardManager._MULTIPLE_GIFT_PROCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.WinbackSelectableRewardManager"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.selectable_reward.common.WinbackSelectableRewardManager.getBonusOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.WinbackSelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.WinbackSelectableRewardManager.getFirstOfferGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.WinbackSelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.common.WinbackSelectableRewardManager.getRawBonusOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.WinbackSelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.WinbackSelectableRewardManager.isFeatureReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.common.WinbackSelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy

### gui.selectable_reward.common.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.selectable_reward.common.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.makeError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.common.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.selectable_reward.common.EpicSelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.selectable_reward.common.EpicSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.EpicSelectableRewardManager.getSelectableBonuses (Runtime class dictionary)
- gui.selectable_reward.common.EpicSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.EpicSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.selectable_reward.common.ReceiveOfferGiftProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.selectable_reward.common.ReceiveOfferGiftProcessor - **DECLARES_METHOD** -> gui.selectable_reward.common.ReceiveOfferGiftProcessor._successHandler (Runtime class dictionary)
- gui.selectable_reward.common.ReceiveOfferGiftProcessor - **DECLARES_METHOD** -> gui.selectable_reward.common.ReceiveOfferGiftProcessor._request (Runtime class dictionary)
- gui.selectable_reward.common.ReceiveOfferGiftProcessor - **DECLARES_METHOD** -> gui.selectable_reward.common.ReceiveOfferGiftProcessor._errorHandler (Runtime class dictionary)
- gui.selectable_reward.common.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.WinbackSelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.selectable_reward.common.WinbackSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.WinbackSelectableRewardManager.getBonusOffer (Runtime class dictionary)
- gui.selectable_reward.common.WinbackSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.WinbackSelectableRewardManager._MULTIPLE_GIFT_PROCESSOR (Runtime class dictionary)
- gui.selectable_reward.common.WinbackSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.WinbackSelectableRewardManager.getFirstOfferGift (Runtime class dictionary)
- gui.selectable_reward.common.WinbackSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.WinbackSelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.selectable_reward.common.WinbackSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.WinbackSelectableRewardManager.getRawBonusOptions (Runtime class dictionary)
- gui.selectable_reward.common - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.selectable_reward.common.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.stop (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.update (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.fini (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.init (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.selectable_reward.common.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.start (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.common.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.selectable_reward.common.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.selectable_reward.common.IItemsCache - **DECLARES_PROPERTY** -> gui.selectable_reward.common.IItemsCache.waitForSync (Runtime property descriptor)
- gui.selectable_reward.common.IItemsCache - **DECLARES_PROPERTY** -> gui.selectable_reward.common.IItemsCache.items (Runtime property descriptor)
- gui.selectable_reward.common.IItemsCache - **DECLARES_PROPERTY** -> gui.selectable_reward.common.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.selectable_reward.common.IItemsCache - **DECLARES_METHOD** -> gui.selectable_reward.common.IItemsCache.update (Runtime class dictionary)
- gui.selectable_reward.common.IItemsCache - **DECLARES_METHOD** -> gui.selectable_reward.common.IItemsCache.fini (Runtime class dictionary)
- gui.selectable_reward.common.IItemsCache - **DECLARES_METHOD** -> gui.selectable_reward.common.IItemsCache.init (Runtime class dictionary)
- gui.selectable_reward.common.IItemsCache - **DECLARES_METHOD** -> gui.selectable_reward.common.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor - **DECLARES_METHOD** -> gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor._successHandler (Runtime class dictionary)
- gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor - **DECLARES_METHOD** -> gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor._request (Runtime class dictionary)
- gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor - **DECLARES_METHOD** -> gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor._errorHandler (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.isOutOfDate (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.showWhenZeroCurrency (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.giftToken (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_METHOD** -> gui.selectable_reward.common.OfferEventData.getGift (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData - **DECLARES_METHOD** -> gui.selectable_reward.common.OfferEventData.getFirstGift (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.id (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.availableGiftsCount (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.clicksCount (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.cdnSignBigImgPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.cdnGiftsTokenImgPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.priority (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_METHOD** -> gui.selectable_reward.common.OfferEventData.getAllGifts (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData - **DECLARES_METHOD** -> gui.selectable_reward.common.OfferEventData.getGiftAvailableCount (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.isOfferUnlocked (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.cdnLocFilePath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData._tokensCache (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData._receivedGifts (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.cdnLogoPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.showPrice (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.availableGifts (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.showBanner (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_METHOD** -> gui.selectable_reward.common.OfferEventData.getFinishTimeLeft (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.showInGUI (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.cdnBannerLogoPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.availableTokens (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.isOfferAvailable (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.isOutOfLimit (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_METHOD** -> gui.selectable_reward.common.OfferEventData.getFinishTime (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.cdnGiftsBackgroundPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.giftTokenCount (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.cdnSignSmallImgPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.expiration (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferEventData.token (Runtime property descriptor)
- gui.selectable_reward.common.WinbackMultipleOfferProcessor - **INHERITS** -> gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor (Runtime class __bases__)
- gui.selectable_reward.common.WinbackMultipleOfferProcessor - **DECLARES_METHOD** -> gui.selectable_reward.common.WinbackMultipleOfferProcessor._successHandler (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.fini (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.init (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_PROPERTY** -> gui.selectable_reward.common.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isActive (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController - **DECLARES_METHOD** -> gui.selectable_reward.common.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.selectable_reward.common.RankedSelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.selectable_reward.common.RankedSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.RankedSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.selectable_reward.common.BattleMattersSelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.selectable_reward.common.BattleMattersSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.BattleMattersSelectableRewardManager.getBonusOffer (Runtime class dictionary)
- gui.selectable_reward.common.BattleMattersSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.BattleMattersSelectableRewardManager._SINGLE_GIFT_PROCESSOR (Runtime class dictionary)
- gui.selectable_reward.common.BattleMattersSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.BattleMattersSelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.selectable_reward.common.BattleMattersSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.BattleMattersSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.selectable_reward.common - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.selectable_reward.common.Features - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.selectable_reward.common.Features - **DECLARES_METHOD** -> gui.selectable_reward.common.Features._member_type_ (Runtime class dictionary)
- gui.selectable_reward.common.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.selectable_reward.common.TooltipData - **DECLARES_METHOD** -> gui.selectable_reward.common.TooltipData._make (Runtime class dictionary)
- gui.selectable_reward.common.TooltipData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.TooltipData.specialArgs (Runtime property descriptor)
- gui.selectable_reward.common.TooltipData - **DECLARES_METHOD** -> gui.selectable_reward.common.TooltipData._asdict (Runtime class dictionary)
- gui.selectable_reward.common.TooltipData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.TooltipData.isSpecial (Runtime property descriptor)
- gui.selectable_reward.common.TooltipData - **DECLARES_METHOD** -> gui.selectable_reward.common.TooltipData._replace (Runtime class dictionary)
- gui.selectable_reward.common.TooltipData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.selectable_reward.common.TooltipData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.TooltipData.specialAlias (Runtime property descriptor)
- gui.selectable_reward.common.TooltipData - **DECLARES_PROPERTY** -> gui.selectable_reward.common.TooltipData.tooltip (Runtime property descriptor)
- gui.selectable_reward.common.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.selectable_reward.common.IWinbackController - **DECLARES_METHOD** -> gui.selectable_reward.common.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController - **DECLARES_METHOD** -> gui.selectable_reward.common.IWinbackController.isFinished (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController - **DECLARES_PROPERTY** -> gui.selectable_reward.common.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.selectable_reward.common.IWinbackController - **DECLARES_METHOD** -> gui.selectable_reward.common.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController - **DECLARES_METHOD** -> gui.selectable_reward.common.IWinbackController.getQuestType (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController - **DECLARES_METHOD** -> gui.selectable_reward.common.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController - **DECLARES_METHOD** -> gui.selectable_reward.common.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController - **DECLARES_METHOD** -> gui.selectable_reward.common.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController - **DECLARES_PROPERTY** -> gui.selectable_reward.common.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.selectable_reward.common.IWinbackController - **DECLARES_METHOD** -> gui.selectable_reward.common.IWinbackController.isEnabled (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController - **DECLARES_PROPERTY** -> gui.selectable_reward.common.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.selectable_reward.common.IWinbackController - **DECLARES_METHOD** -> gui.selectable_reward.common.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController - **DECLARES_METHOD** -> gui.selectable_reward.common.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController - **DECLARES_METHOD** -> gui.selectable_reward.common.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController - **DECLARES_METHOD** -> gui.selectable_reward.common.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.selectable_reward.common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.selectable_reward.common.SelectableBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.selectable_reward.common.SelectableBonus - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableBonus.formatValue (Runtime class dictionary)
- gui.selectable_reward.common.SelectableBonus - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableBonus.getLightViewModelData (Runtime class dictionary)
- gui.selectable_reward.common.SelectableBonus - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableBonus.getType (Runtime class dictionary)
- gui.selectable_reward.common.SelectableBonus - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableBonus.isShowInGUI (Runtime class dictionary)
- gui.selectable_reward.common.OfferGift - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.buttonLabel (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.description (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.bonus (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.price (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.fromCdn (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.rentType (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.rentValue (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.isVehicle (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.bonusType (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.id (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.icon (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.title (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.isDisabled (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.giftCount (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.nationFlag (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.cdnImagePath (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.bonuses (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_METHOD** -> gui.selectable_reward.common.OfferGift.limit (Runtime class dictionary)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.inventoryCount (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.cdnIconPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.highlight (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.rawBonuses (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.isWithSlotBonus (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift - **DECLARES_PROPERTY** -> gui.selectable_reward.common.OfferGift.cdnLocFilePath (Runtime property descriptor)
- gui.selectable_reward.common - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.selectable_reward.common.SelectableRewardManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.getRemainedChoices (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.getBonusReceivedOptions (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager._SINGLE_GIFT_PROCESSOR (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.giftRawBonusesExtractor (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.getBonusOptions (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.getAvailableSelectableBonuses (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager._getBonusOfferToken (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.chooseRewards (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager._iterAvailableTokens (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager._packTokenData (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager._getFeatureTokens (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.getRemainedChoicesForFeature (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager._SelectableRewardManager__isAvailableBonus (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.defaultGiftExtractor (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager._getGiftTokenFromOffer (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager._MULTIPLE_GIFT_PROCESSOR (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.chooseReward (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager._getBonusOffer (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.getSelectableBonuses (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.SelectableRewardManager.giftBonusesExtractor (Runtime class dictionary)
- gui.selectable_reward.common.BattlePassSelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.selectable_reward.common.BattlePassSelectableRewardManager - **DECLARES_METHOD** -> gui.selectable_reward.common.BattlePassSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.selectable_reward.common.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.BattleMattersOfferProcessor - **INHERITS** -> gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor (Runtime class __bases__)
- gui.selectable_reward.common.BattleMattersOfferProcessor - **DECLARES_METHOD** -> gui.selectable_reward.common.BattleMattersOfferProcessor._successHandler (Runtime class dictionary)