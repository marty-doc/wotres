# gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter
- **Objects:** 305
- **Updated:** 2026-12-02 11:13:54

## Objects

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/reward_progress_block_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BaseBlockPresenter", 
    "DAILY_QUESTS_CONFIG", 
    "IBattlePassController", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWinbackController", 
    "MainRewardTooltip", 
    "OFFERS_ENABLED_KEY", 
    "OffersState", 
    "R", 
    "RewardProgressBlockModel", 
    "RewardProgressBlockPresenter", 
    "RewardProgressTypes", 
    "SelectableRewardTooltip", 
    "WinBackProgress", 
    "WinBackQuestModel", 
    "absolute_import", 
    "dependency", 
    "getDailyEpicQuestToken", 
    "getDailyMissionsBonusPacker", 
    "getLastWinbackQuestData", 
    "getRewardProgressType", 
    "getSortedWinbackQuests", 
    "getWinbackBonusPacker", 
    "getWinbackCompletedQuestsCount", 
    "getWinbackQuestsData", 
    "getWinbackRewardsTimeLeft", 
    "packQuestBonusModelAndTooltipData", 
    "packWinbackBonusModelAndTooltipData", 
    "showWinbackSelectRewardView", 
    "typing", 
    "visitEventsGUI"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_BaseBlockPresenter__onTabChange", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getTooltipData", 
    "_markQuestsAsVisited", 
    "_onLeaveTab", 
    "_onLoaded", 
    "_onSyncCompleted", 
    "createToolTip", 
    "createToolTipContent", 
    "eventsCache", 
    "gameSession", 
    "isInRequiredTab"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._BaseBlockPresenter__onTabChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ume)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._markQuestsAsVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._onLeaveTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter.isInRequiredTab

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.DAILY_QUESTS_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

daily_quests_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Vehicle Customization, Entities and Components

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache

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

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController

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

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_MainRewardTooltip__updateRewards", 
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

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip._MainRewardTooltip__updateRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.OFFERS_ENABLED_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isOffersEnabled

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.OffersState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AVAILABLE", 
    "DISABLED", 
    "NO_OFFERS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.OffersState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.OffersState"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "epicQuestProgress", 
    "getEpicQuestProgressType", 
    "getProgressType", 
    "getWinBackProgressType", 
    "setProgressType", 
    "winBackProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.epicQuestProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.getEpicQuestProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.getProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.getWinBackProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.setProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.winBackProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createWinbackQuestModel", 
    "_getEvents", 
    "_getWinbackOffersState", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onServerSettingsChanged", 
    "_onSyncCompleted", 
    "_onTakeAllReward", 
    "_onTakeReward", 
    "_onUpdateBattlePassData", 
    "_onWinbackConfigUpdated", 
    "_updateBattlePassData", 
    "_updateCommonData", 
    "_updateEpicQuestProgress", 
    "_updateModel", 
    "_updateOffersData", 
    "_updateWinbackData", 
    "_updateWinbackQuestProgress", 
    "battlePassController", 
    "createToolTipContent", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "progressType", 
    "viewModel", 
    "winbackController"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._createWinbackQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questNumber, questData, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._getWinbackOffersState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._markQuestsAsVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onTakeAllReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onUpdateBattlePassData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onWinbackConfigUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Resources and Configuration, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateBattlePassData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateEpicQuestProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateOffersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateWinbackData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateWinbackQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter.progressType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLED", 
    "EPICQUEST", 
    "WINBACK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressTypes"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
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

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, isDiscount, researchDiscount, purchaseDiscount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getIsBattlePassActive", 
    "getOffersState", 
    "getQuests", 
    "getQuestsType", 
    "getTimeLeftToClaim", 
    "onTakeAllRewards", 
    "onTakeReward", 
    "setIsBattlePassActive", 
    "setOffersState", 
    "setQuests", 
    "setTimeLeftToClaim"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.reward_progress.quest_progress_model.QuestProgressModel"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getIsBattlePassActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getOffersState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getTimeLeftToClaim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setIsBattlePassActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setOffersState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setTimeLeftToClaim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getQuestNumber", 
    "getRewards", 
    "getRewardsType", 
    "setQuestNumber", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.getQuestNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.setQuestNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getDailyEpicQuestToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getDailyMissionsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getLastWinbackQuestData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sortedQuests, winBackData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getRewardProgressType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getSortedWinbackQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getWinbackBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getWinbackCompletedQuestsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getWinbackQuestsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sortedQuests, dailyQuestTokensCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getWinbackRewardsTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.packQuestBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.packWinbackBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.showWinbackSelectRewardView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (selectableBonusTokens=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.visitEventsGUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (events)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

## Relationships

- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip._MainRewardTooltip__updateRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter.isInRequiredTab (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._BaseBlockPresenter__onTabChange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._onLeaveTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._onLoaded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.winBackProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.getEpicQuestProgressType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.epicQuestProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.setProgressType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.getWinBackProgressType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.getProgressType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.OffersState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.OffersState - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.OffersState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.reward_progress.quest_progress_model.QuestProgressModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getTimeLeftToClaim (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getQuestsType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setOffersState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getOffersState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setIsBattlePassActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getIsBattlePassActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setTimeLeftToClaim (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateOffersData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateWinbackData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateEpicQuestProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateBattlePassData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onWinbackConfigUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._getWinbackOffersState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onTakeAllReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onUpdateBattlePassData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._createWinbackQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onTakeReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateWinbackQuestProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateCommonData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter.progressType (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressTypes - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.getQuestNumber (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.setQuestNumber (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.getRewardsType (Runtime class dictionary)