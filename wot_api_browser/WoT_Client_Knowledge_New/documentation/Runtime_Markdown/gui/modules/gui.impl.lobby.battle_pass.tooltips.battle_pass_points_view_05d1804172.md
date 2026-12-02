# gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view
- **Objects:** 179
- **Updated:** 2026-12-02 11:10:46

## Objects

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_points_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattlePassPointsTooltip", 
    "BattlePassPointsViewModel", 
    "IBattlePassController", 
    "IItemsCache", 
    "R", 
    "RewardPointsModel", 
    "VehicleItemModel", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getWotPlusBattlePassTier", 
    "getWotPlusPerBattlePoints", 
    "isValidWotPlusTier", 
    "logging"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BattlePassPointsTooltip__battlePassController", 
    "_BattlePassPointsTooltip__itemsCache", 
    "_BattlePassPointsTooltip__setPointsInfo", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip._BattlePassPointsTooltip__setPointsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsWotPlusShown", 
    "getRewardPointsType", 
    "getVehiclesListType", 
    "rewardPoints", 
    "setIsWotPlusShown", 
    "vehiclesList"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.getIsWotPlusShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.getRewardPointsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.getVehiclesListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.rewardPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.setIsWotPlusShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.vehiclesList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getExternalPointsLose", 
    "getExternalPointsWin", 
    "getIsSpecial", 
    "getPointsLose", 
    "getPointsWin", 
    "getTopCount", 
    "setExternalPointsLose", 
    "setExternalPointsWin", 
    "setIsSpecial", 
    "setPointsLose", 
    "setPointsWin", 
    "setTopCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getExternalPointsLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getExternalPointsWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getIsSpecial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getPointsLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getPointsWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getTopCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setExternalPointsLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setExternalPointsWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setIsSpecial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setPointsLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setPointsWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setTopCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getTextResource", 
    "getVehicleBonus", 
    "getVehicleLevel", 
    "getVehicleName", 
    "getVehicleTop", 
    "getVehicleType", 
    "setIsElite", 
    "setTextResource", 
    "setVehicleBonus", 
    "setVehicleLevel", 
    "setVehicleName", 
    "setVehicleTop", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getTextResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setIsElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setTextResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleTop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.getWotPlusBattlePassTier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.getWotPlusPerBattlePoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.isValidWotPlusTier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tierID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.setIsWotPlusShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.getVehiclesListType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.vehiclesList (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.rewardPoints (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.getIsWotPlusShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.getRewardPointsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getTextResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setTextResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleTop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleTop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getTopCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setExternalPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setExternalPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getExternalPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getExternalPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getIsSpecial (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setTopCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setIsSpecial (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip._BattlePassPointsTooltip__setPointsInfo (Runtime class dictionary)