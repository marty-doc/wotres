# skeletons.gui.game_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.game_control
- **Objects:** 350
- **Updated:** 2026-12-02 11:22:46

## Objects

### skeletons.gui.game_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/game_control.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 100, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "IAOGASController", 
    "IAchievements20Controller", 
    "IAchievements20EarningController", 
    "IAchievementsController", 
    "IAnonymizerController", 
    "IAwardController", 
    "IBadgesController", 
    "IBattlePassController", 
    "IBattleRoyaleController", 
    "IBattleRoyaleTournamentController", 
    "IBlueprintsConvertSaleController", 
    "IBlurController", 
    "IBlurEffect", 
    "IBoostersController", 
    "IBrowserController", 
    "IChinaController", 
    "IClanLockController", 
    "IClanNotificationController", 
    "ICollectionsSystemController", 
    "ICommendationsController", 
    "IComp7Controller", 
    "IComp7LightController", 
    "ICraftmachineController", 
    "ICrewController", 
    "IDemoAccCompletionController", 
    "IEasyTankEquipController", 
    "IEntitlementsConsumer", 
    "IEntitlementsController", 
    "IEpicBattleMetaGameController", 
    "IEventBattlesController", 
    "IEventsNotificationsController", 
    "IExchangeRate", 
    "IExchangeRateWithDiscounts", 
    "IExchangeRateWithDiscountsOperations", 
    "IExchangeRatesWithDiscountsProvider", 
    "IExternalLinksController", 
    "IFadingController", 
    "IFestivityController", 
    "IFunRandomController", 
    "IGameController", 
    "IGameSessionController", 
    "IGameStateTracker", 
    "IGameWindowController", 
    "IGiftSystemController", 
    "IGraphicsOptimizationController", 
    "IHangarGuiController", 
    "IHangarLoadingController", 
    "IHangarSpaceSwitchController", 
    "IHeroTankController", 
    "IIGRController", 
    "IIngameTournamentController", 
    "IInternalLinksController", 
    "ILimitedUIController", 
    "ILiveOpsWebEventsController", 
    "ILoadoutController", 
    "ILootBoxSystemController", 
    "IManualController", 
    "IMapboxController", 
    "IMapsTrainingController", 
    "IMarathonEventsController", 
    "INotifyController", 
    "IOitAvailabilityController", 
    "IOverlayController", 
    "IPlatoonController", 
    "IPromoController", 
    "IQuestsController", 
    "IRTSBattlesController", 
    "IRankedBattlesController", 
    "IReactiveCommunicationService", 
    "IReferralProgramController", 
    "IReloginController", 
    "IRentalsController", 
    "IRestBonusController", 
    "IRestoreController", 
    "IScreenCastController", 
    "ISeasonProvider", 
    "ISeasonsController", 
    "ISeniorityAwardsController", 
    "IServerStatsController", 
    "ISoundEventChecker", 
    "ISpecialSoundCtrl", 
    "ISteamCompletionController", 
    "ITelecomRentalsNotificationController", 
    "ITradeInController", 
    "IVehicleComparisonBasket", 
    "IVehiclePlaylistsController", 
    "IVehiclePostProgressionController", 
    "IW2GTGameController", 
    "IWalletController", 
    "IWinbackController", 
    "IWotPlusController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.IAchievements20Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "getAchievementEditingEnabledStatus", 
    "getAchievementsTabCounter", 
    "getFirstEntryStatus", 
    "getInitialBattleCount", 
    "getMaxWtrPoints", 
    "getMedalAddedStatus", 
    "getMedalCountInfo", 
    "getPrevAchievementsList", 
    "getRatingCalculatedStatus", 
    "getRatingChangedStatus", 
    "getWtrPrevPoints", 
    "getWtrPrevPointsNotification", 
    "getWtrPrevRank", 
    "getWtrPrevSubRank", 
    "onRankDecrease", 
    "onRankIncrease", 
    "onSummaryPageVisited", 
    "onUpdate", 
    "setAchievementEditingEnabledStatus", 
    "setFirstEntryStatus", 
    "setInitialBattleCount", 
    "setMaxWtrPoints", 
    "setMedalAddedStatus", 
    "setMedalCountInfo", 
    "setPrevAchievementsList", 
    "setRatingCalculatedStatus", 
    "setRatingChangedStatus", 
    "setWtrPrevPoints", 
    "setWtrPrevPointsNotification", 
    "setWtrPrevRank", 
    "setWtrPrevSubRank", 
    "showEditAvailable", 
    "showNewSummaryEnabled", 
    "showRankedComplete", 
    "showRatingChanged", 
    "showRatingUpgrade"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.getAchievementEditingEnabledStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.getAchievementsTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IAchievements20Controller.getFirstEntryStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.getInitialBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IAchievements20Controller.getMaxWtrPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.getMedalAddedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.getMedalCountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.getPrevAchievementsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.getRatingCalculatedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.getRatingChangedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.getWtrPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.getWtrPrevPointsNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.getWtrPrevRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.getWtrPrevSubRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.onSummaryPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.setAchievementEditingEnabledStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.setFirstEntryStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.setInitialBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IAchievements20Controller.setMaxWtrPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.setMedalAddedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.setMedalCountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.setPrevAchievementsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.setRatingCalculatedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.setRatingChangedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.setWtrPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.setWtrPrevPointsNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.setWtrPrevRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.setWtrPrevSubRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.showEditAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.showNewSummaryEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.showRankedComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IAchievements20Controller.showRatingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IAchievements20Controller.showRatingUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IBattlePassController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### skeletons.gui.game_control.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.game_control.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### skeletons.gui.game_control.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.game_control.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.game_control.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.game_control.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.game_control.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.game_control.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBoostersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getExpirableBoosters", 
    "isGameModeSupported", 
    "onBoostersDataUpdate", 
    "onClanReserveTick", 
    "onGameModeStatusChange", 
    "onPersonalReserveTick", 
    "selectRandomBattle", 
    "setCardHintSeenFor", 
    "shouldShowOnBoardingCardHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### skeletons.gui.game_control.IBoostersController.getExpirableBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBoostersController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### skeletons.gui.game_control.IBoostersController.isGameModeSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBoostersController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Entities and Components, User Interface

### skeletons.gui.game_control.IBoostersController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBoostersController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, User Interface

### skeletons.gui.game_control.IBoostersController.setCardHintSeenFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBoostersController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### skeletons.gui.game_control.IBoostersController.shouldShowOnBoardingCardHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBoostersController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### skeletons.gui.game_control.IBrowserController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.game_control.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.game_control.IChinaController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "showBrowser"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IChinaController.showBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IChinaController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ICollectionsSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.ICollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.game_control.ICollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.IDemoAccCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isDemoAccount", 
    "isDemoAccountOnce", 
    "isInDemoAccRegistration"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IDemoAccCompletionController.isDemoAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IDemoAccCompletionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IDemoAccCompletionController.isDemoAccountOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IDemoAccCompletionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IDemoAccCompletionController.isInDemoAccRegistration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "skeletons.gui.game_control.IDemoAccCompletionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IFunRandomController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### skeletons.gui.game_control.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.game_control.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### skeletons.gui.game_control.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### skeletons.gui.game_control.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### skeletons.gui.game_control.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IHangarLoadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isHangarLoadedAfterLogin", 
    "onHangarLoadedAfterLogin"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.game_control.IHangarLoadingController.isHangarLoadedAfterLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IHangarLoadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.game_control.IIGRController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IIGRController.getRoomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IIGRController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IIGRController.getXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IIGRController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IManualController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getNewContentCount", 
    "getView", 
    "isActivated", 
    "pageFilter", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IManualController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IManualController.getNewContentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IManualController.getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IManualController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_control.IManualController.isActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IManualController.pageFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pageType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IManualController.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.game_control.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.game_control.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IQuestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getAllAvailableQuests", 
    "getCurrentModeQuestsForVehicle", 
    "getFirstAvailableQuest", 
    "getInventoryVehicles", 
    "getQuestForVehicle", 
    "getQuestGroups", 
    "isAnyQuestAvailable", 
    "isNewbiePlayer"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.IQuestsController.getAllAvailableQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.IQuestsController.getCurrentModeQuestsForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IQuestsController.getFirstAvailableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.IQuestsController.getInventoryVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.IQuestsController.getQuestForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.IQuestsController.getQuestGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.IQuestsController.isAnyQuestAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.IQuestsController.isNewbiePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IQuestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.IRentalsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IRentalsController.filterRentPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IRentalsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### skeletons.gui.game_control.IRentalsController.getRentPackagesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices, currentRentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IRentalsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### skeletons.gui.game_control.IRentalsController.getRentPriceOfPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, rentType, packageID, package)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IRentalsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### skeletons.gui.game_control.IScreenCastController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_control.ISeasonProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getModeSettings", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getClosestStateChangeTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getCurrentOrNextActiveCycleNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getEventEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.game_control.ISeasonProvider.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### skeletons.gui.game_control.ISeasonProvider.getNextSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getPreviousSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getQuestsTimerLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Timers and Scheduling

### skeletons.gui.game_control.ISeasonProvider.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getSeasonsPassed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### skeletons.gui.game_control.ISeasonProvider.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.hasAvailablePrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.hasConfiguredPrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### skeletons.gui.game_control.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.isInPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.isNotSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeasonProvider.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeniorityAwardsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### skeletons.gui.game_control.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### skeletons.gui.game_control.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### skeletons.gui.game_control.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### skeletons.gui.game_control.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### skeletons.gui.game_control.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### skeletons.gui.game_control.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### skeletons.gui.game_control.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IServerStatsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormattedStats", 
    "getStats", 
    "onStatsReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IServerStatsController.getFormattedStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IServerStatsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.IServerStatsController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IServerStatsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISoundEventChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "lockPlayingSounds", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.game_control.ISoundEventChecker.lockPlayingSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISoundEventChecker"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.game_control.ISoundEventChecker.unlockPlayingSounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISoundEventChecker"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.game_control.ISpecialSoundCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISpecialSoundCtrl.arenaMusicSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISpecialSoundCtrl.checkTagForSpecialVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ISpecialSoundCtrl.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.ISpecialSoundCtrl.specialVoice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ITradeInController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "addTradeInPriceIfNeeded", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "isEnabled", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ITradeInController.addTradeInPriceIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ITradeInController.getAllPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.ITradeInController.getAllPossibleVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.ITradeInController.getExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ITradeInController.getSelectedVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.ITradeInController.getTradeInDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.game_control.ITradeInController.hasAvailableOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.game_control.ITradeInController.selectVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.ITradeInController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.game_control.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_control.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- skeletons.gui.game_control.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isDisabled (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.hasExtra (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getSeasonID (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getChapterIDs (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.activateChapter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getStylesConfig (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getRewardLogic (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getChapterState (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.takeAllRewards (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getSeasonNum (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getChapterIndex (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isPaused (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getFreePoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isRareLevel (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getState (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isChapterExists (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getLevelProgression (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getLevelPoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isFinalLevel (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getChapterConfig (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getSingleAward (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isCompleted (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isValidBattleType (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isHoliday (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isExtraChapter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isActive (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isBought (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isChapterActive (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.isVisible (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- skeletons.gui.game_control.IBattlePassController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattlePassController.getRewardTypes (Runtime class dictionary)
- skeletons.gui.game_control.IManualController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IManualController - **DECLARES_METHOD** -> skeletons.gui.game_control.IManualController.getView (Runtime class dictionary)
- skeletons.gui.game_control.IManualController - **DECLARES_METHOD** -> skeletons.gui.game_control.IManualController.getNewContentCount (Runtime class dictionary)
- skeletons.gui.game_control.IManualController - **DECLARES_METHOD** -> skeletons.gui.game_control.IManualController.isActivated (Runtime class dictionary)
- skeletons.gui.game_control.IManualController - **DECLARES_METHOD** -> skeletons.gui.game_control.IManualController.show (Runtime class dictionary)
- skeletons.gui.game_control.IManualController - **DECLARES_METHOD** -> skeletons.gui.game_control.IManualController.clear (Runtime class dictionary)
- skeletons.gui.game_control.IManualController - **DECLARES_METHOD** -> skeletons.gui.game_control.IManualController.pageFilter (Runtime class dictionary)
- skeletons.gui.game_control.IIGRController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IIGRController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIGRController.getXPFactor (Runtime class dictionary)
- skeletons.gui.game_control.IIGRController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIGRController.getRoomType (Runtime class dictionary)
- skeletons.gui.game_control.IHangarLoadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IHangarLoadingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHangarLoadingController.isHangarLoadedAfterLogin (Runtime class dictionary)
- skeletons.gui.game_control.IScreenCastController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IChinaController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IChinaController - **DECLARES_METHOD** -> skeletons.gui.game_control.IChinaController.showBrowser (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IQuestsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IQuestsController.isAnyQuestAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IQuestsController.getFirstAvailableQuest (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IQuestsController.getAllAvailableQuests (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IQuestsController.getQuestForVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IQuestsController.getCurrentModeQuestsForVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IQuestsController.isNewbiePlayer (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IQuestsController.getQuestGroups (Runtime class dictionary)
- skeletons.gui.game_control.IQuestsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IQuestsController.getInventoryVehicles (Runtime class dictionary)
- skeletons.gui.game_control.ISoundEventChecker - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ISoundEventChecker - **DECLARES_METHOD** -> skeletons.gui.game_control.ISoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- skeletons.gui.game_control.ISoundEventChecker - **DECLARES_METHOD** -> skeletons.gui.game_control.ISoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- skeletons.gui.game_control.IServerStatsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IServerStatsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IServerStatsController.getStats (Runtime class dictionary)
- skeletons.gui.game_control.IServerStatsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IServerStatsController.getFormattedStats (Runtime class dictionary)
- skeletons.gui.game_control.IDemoAccCompletionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IDemoAccCompletionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IDemoAccCompletionController.isDemoAccount (Runtime property descriptor)
- skeletons.gui.game_control.IDemoAccCompletionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IDemoAccCompletionController.isDemoAccountOnce (Runtime property descriptor)
- skeletons.gui.game_control.IDemoAccCompletionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IDemoAccCompletionController.isInDemoAccRegistration (Runtime property descriptor)
- skeletons.gui.game_control.IAchievements20Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getMedalAddedStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getWtrPrevRank (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getAchievementsTabCounter (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.showRatingUpgrade (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setAchievementEditingEnabledStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setWtrPrevPoints (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getWtrPrevPoints (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setWtrPrevPointsNotification (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getRatingChangedStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getWtrPrevPointsNotification (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setWtrPrevSubRank (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getInitialBattleCount (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.showRatingChanged (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getWtrPrevSubRank (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.onSummaryPageVisited (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setMedalAddedStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getPrevAchievementsList (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getRatingCalculatedStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.showRankedComplete (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setRatingChangedStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setInitialBattleCount (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.showNewSummaryEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setPrevAchievementsList (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getMaxWtrPoints (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setMedalCountInfo (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setRatingCalculatedStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setFirstEntryStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getAchievementEditingEnabledStatus (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.showEditAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getMedalCountInfo (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setMaxWtrPoints (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.setWtrPrevRank (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20Controller.getFirstEntryStatus (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IVehicleComparisonBasket - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.IFunProgressions (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.getSettings (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IFunRandomController.notifications (Runtime property descriptor)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IFunRandomController.subModesInfo (Runtime property descriptor)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IFunRandomController.subscription (Runtime property descriptor)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IFunRandomController.subModesHolder (Runtime property descriptor)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.IFunSubscription (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.IFunNotifications (Runtime class dictionary)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IFunRandomController.progressions (Runtime property descriptor)
- skeletons.gui.game_control.IFunRandomController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.config (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- skeletons.gui.game_control.ISeniorityAwardsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.isMapboxMode (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.addProgressionListener (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.addVisitedMap (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.getProgressionData (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.getAlertBlock (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.isMapVisited (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.isActive (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.getModeSettings (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.showSurvey (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapboxController.removeProgressionListener (Runtime class dictionary)
- skeletons.gui.game_control.IMapboxController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IMapboxController.surveyManager (Runtime property descriptor)
- skeletons.gui.game_control.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBrowserController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBrowserController.load (Runtime class dictionary)
- skeletons.gui.game_control.IBrowserController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBrowserController.getAllBrowsers (Runtime class dictionary)
- skeletons.gui.game_control.IBrowserController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBrowserController.removeFilterHandler (Runtime class dictionary)
- skeletons.gui.game_control.IBrowserController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBrowserController.addFilterHandler (Runtime class dictionary)
- skeletons.gui.game_control.IBrowserController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBrowserController.getBrowser (Runtime class dictionary)
- skeletons.gui.game_control.IBrowserController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBrowserController.delBrowser (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.isNotSet (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.isInPrimeTime (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getNextSeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getTimer (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getCurrentCycleID (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getSeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getPreviousSeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.hasAnySeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getPeriodInfo (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.isFrozen (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.isBattlesPossible (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getSeasonsPassed (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getPrimeTimes (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getModeSettings (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getAllSeasons (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getCurrentSeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- skeletons.gui.game_control.ISpecialSoundCtrl - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ISpecialSoundCtrl - **DECLARES_METHOD** -> skeletons.gui.game_control.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- skeletons.gui.game_control.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- skeletons.gui.game_control.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- skeletons.gui.game_control.ISpecialSoundCtrl - **DECLARES_METHOD** -> skeletons.gui.game_control.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- skeletons.gui.game_control.ISpecialSoundCtrl - **DECLARES_METHOD** -> skeletons.gui.game_control.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- skeletons.gui.game_control.ISpecialSoundCtrl - **DECLARES_METHOD** -> skeletons.gui.game_control.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- skeletons.gui.game_control.IBoostersController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBoostersController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBoostersController.isGameModeSupported (Runtime class dictionary)
- skeletons.gui.game_control.IBoostersController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBoostersController.getExpirableBoosters (Runtime class dictionary)
- skeletons.gui.game_control.IBoostersController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- skeletons.gui.game_control.IBoostersController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBoostersController.setCardHintSeenFor (Runtime class dictionary)
- skeletons.gui.game_control.IBoostersController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBoostersController.selectRandomBattle (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.getCollection (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ICollectionsSystemController.cache (Runtime property descriptor)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.getCollections (Runtime class dictionary)
- skeletons.gui.game_control.ICollectionsSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- skeletons.gui.game_control.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IRentalsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- skeletons.gui.game_control.IRentalsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- skeletons.gui.game_control.IRentalsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRentalsController.filterRentPackages (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.getExpirationTime (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.getTradeInPrice (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.getConfig (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- skeletons.gui.game_control.ITradeInController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- skeletons.gui.game_control.IBlueprintsConvertSaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILimitedUIController.isInited (Runtime property descriptor)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILimitedUIController.stopObserves (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILimitedUIController.completeRule (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILimitedUIController.completeAllRules (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILimitedUIController.isEnabled (Runtime property descriptor)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILimitedUIController.startObserves (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILimitedUIController.version (Runtime property descriptor)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILimitedUIController.stopObserve (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILimitedUIController.configVersion (Runtime property descriptor)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILimitedUIController.startObserve (Runtime class dictionary)
- skeletons.gui.game_control.ILimitedUIController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- skeletons.gui.game_control.ICommendationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ICommendationsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- skeletons.gui.game_control.ICommendationsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- skeletons.gui.game_control.INotifyController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IOitAvailabilityController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IOitAvailabilityController - **DECLARES_METHOD** -> skeletons.gui.game_control.IOitAvailabilityController.isOitEnabledForPreset (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsConsumer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_control.IEntitlementsConsumer - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IEntitlementsConsumer.isConsumesEntitlements (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRate - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_control.IExchangeRate - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRate.allPersonalLimitedDiscounts (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRate - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRate.getExchangeRateName (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRate - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRate.unlimitedDiscountInfo (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRate - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRate.defaultRate (Runtime property descriptor)
- skeletons.gui.game_control.IReferralProgramController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IReferralProgramController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- skeletons.gui.game_control.IReferralProgramController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IReferralProgramController.isEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IReferralProgramController - **DECLARES_METHOD** -> skeletons.gui.game_control.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- skeletons.gui.game_control.IReferralProgramController - **DECLARES_METHOD** -> skeletons.gui.game_control.IReferralProgramController.updateBubble (Runtime class dictionary)
- skeletons.gui.game_control.IReferralProgramController - **DECLARES_METHOD** -> skeletons.gui.game_control.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- skeletons.gui.game_control.IReferralProgramController - **DECLARES_METHOD** -> skeletons.gui.game_control.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- skeletons.gui.game_control.IGameWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IGameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameWindowController.getUrl (Runtime class dictionary)
- skeletons.gui.game_control.IGameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameWindowController.showWindow (Runtime class dictionary)
- skeletons.gui.game_control.IGameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameWindowController.hideWindow (Runtime class dictionary)
- skeletons.gui.game_control.IGameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameWindowController._getUrl (Runtime class dictionary)
- skeletons.gui.game_control.ISteamCompletionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ISteamCompletionController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- skeletons.gui.game_control.ISteamCompletionController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- skeletons.gui.game_control.ISteamCompletionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- skeletons.gui.game_control.ISteamCompletionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- skeletons.gui.game_control.ISteamCompletionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- skeletons.gui.game_control.ISteamCompletionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- skeletons.gui.game_control.IAnonymizerController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IAnonymizerController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IAnonymizerController.isAnonymized (Runtime property descriptor)
- skeletons.gui.game_control.IAnonymizerController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IAnonymizerController.isRestricted (Runtime property descriptor)
- skeletons.gui.game_control.IAnonymizerController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IAnonymizerController.isEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IAnonymizerController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IAnonymizerController.isInBattle (Runtime property descriptor)
- skeletons.gui.game_control.IAnonymizerController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAnonymizerController.setAnonymized (Runtime class dictionary)
- skeletons.gui.game_control.ITelecomRentalsNotificationController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ITelecomRentalsNotificationController - **DECLARES_METHOD** -> skeletons.gui.game_control.ITelecomRentalsNotificationController.processSwitchNotifications (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePlaylistsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRateWithDiscountsOperations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_control.IExchangeRateWithDiscountsOperations - **DECLARES_METHOD** -> skeletons.gui.game_control.IExchangeRateWithDiscountsOperations.calculateGoldToExchange (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRateWithDiscountsOperations - **DECLARES_METHOD** -> skeletons.gui.game_control.IExchangeRateWithDiscountsOperations.calculateExchange (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRateWithDiscountsOperations - **DECLARES_METHOD** -> skeletons.gui.game_control.IExchangeRateWithDiscountsOperations.calculateResourceToExchange (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.subModes (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.rating (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isQualificationActive (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.bans (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.isElite (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.qualificationState (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.progression (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isModePrbActive (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.leaderboard (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.isOffline (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getViewData (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isFrozen (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.banDuration (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.activityPoints (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.battleModifiers (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.getRanksConfig (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7Controller.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IComp7Controller - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7Controller.isBanned (Runtime property descriptor)
- skeletons.gui.game_control.ISeasonsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ISeasonsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonsController.isSeasonCycleActive (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonsController.isWithinSeasonTime (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonsController.hasAnySeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonsController.getCurrentCycleID (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonsController.isSeasonActive (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonsController.getCurrentSeason (Runtime class dictionary)
- skeletons.gui.game_control.ISeasonsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ISeasonsController.getSeason (Runtime class dictionary)
- skeletons.gui.game_control.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IEventBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEventBattlesController.getConfig (Runtime class dictionary)
- skeletons.gui.game_control.IEventBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEventBattlesController.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IEventBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEventBattlesController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IEventBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEventBattlesController.isFrozen (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- skeletons.gui.game_control.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IWalletController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IWalletController.status (Runtime property descriptor)
- skeletons.gui.game_control.IWalletController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IWalletController.componentsStatuses (Runtime property descriptor)
- skeletons.gui.game_control.IWalletController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IWalletController.isAvailable (Runtime property descriptor)
- skeletons.gui.game_control.IWalletController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IWalletController.isNotAvailable (Runtime property descriptor)
- skeletons.gui.game_control.IWalletController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IWalletController.isSyncing (Runtime property descriptor)
- skeletons.gui.game_control.IHeroTankController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IHeroTankController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHeroTankController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHeroTankController.setEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHeroTankController.setInteractive (Runtime class dictionary)
- skeletons.gui.game_control.IHeroTankController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.fightClick (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getQuests (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getModeState (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.isActive (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- skeletons.gui.game_control.IBattleRoyaleController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBattleRoyaleController.getStats (Runtime class dictionary)
- skeletons.gui.game_control.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IRestoreController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- skeletons.gui.game_control.IRestoreController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- skeletons.gui.game_control.IRestoreController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- skeletons.gui.game_control.IRestoreController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IIngameTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIngameTournamentController.openOfferGifts (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIngameTournamentController.getTournamentState (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIngameTournamentController.openShop (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIngameTournamentController.getNextShowmatch (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- skeletons.gui.game_control.IIngameTournamentController - **DECLARES_METHOD** -> skeletons.gui.game_control.IIngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- skeletons.gui.game_control.IEventsNotificationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IEventsNotificationsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- skeletons.gui.game_control.IFestivityController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IFestivityController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFestivityController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IVehiclePostProgressionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- skeletons.gui.game_control.IVehiclePostProgressionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IGameStateTracker - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IGameStateTracker - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameStateTracker.removeController (Runtime class dictionary)
- skeletons.gui.game_control.IGameStateTracker - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameStateTracker.addController (Runtime class dictionary)
- skeletons.gui.game_control.IGameStateTracker - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameStateTracker.onAccountShowGUI (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20EarningController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IAchievements20EarningController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20EarningController.pause (Runtime class dictionary)
- skeletons.gui.game_control.IAchievements20EarningController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievements20EarningController.resume (Runtime class dictionary)
- skeletons.gui.game_control - **IMPORTS** -> typing (Runtime module namespace reference)
- skeletons.gui.game_control.IBadgesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBadgesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBadgesController.getPrefix (Runtime class dictionary)
- skeletons.gui.game_control.IBadgesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBadgesController.getSuffix (Runtime class dictionary)
- skeletons.gui.game_control.IBadgesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBadgesController.select (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getClientShields (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getCompensation (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.isYearGap (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getDivisions (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getClientRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.runQuests (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.isUnset (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getDivision (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- skeletons.gui.game_control.IRankedBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- skeletons.gui.game_control.IHangarSpaceSwitchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IHangarSpaceSwitchController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- skeletons.gui.game_control.IHangarSpaceSwitchController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- skeletons.gui.game_control.IClanLockController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IRestBonusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IRestBonusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- skeletons.gui.game_control.IRestBonusController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IRestBonusController.restBonusQuests (Runtime property descriptor)
- skeletons.gui.game_control.IRestBonusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- skeletons.gui.game_control.IRestBonusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- skeletons.gui.game_control.IRestBonusController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- skeletons.gui.game_control.IRestBonusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRestBonusController.getXpFactor (Runtime class dictionary)
- skeletons.gui.game_control.IRestBonusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- skeletons.gui.game_control.IRestBonusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- skeletons.gui.game_control.ICrewController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ICrewController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICrewController.setWidgetData (Runtime class dictionary)
- skeletons.gui.game_control.ICrewController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICrewController.getWidgetData (Runtime class dictionary)
- skeletons.gui.game_control.IReloginController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IReloginController - **DECLARES_METHOD** -> skeletons.gui.game_control.IReloginController.doRelogin (Runtime class dictionary)
- skeletons.gui.game_control.IReloginController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IReloginController.isActive (Runtime property descriptor)
- skeletons.gui.game_control.ILoadoutController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ILoadoutController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILoadoutController.interactor (Runtime property descriptor)
- skeletons.gui.game_control.ILoadoutController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILoadoutController.setInteractor (Runtime class dictionary)
- skeletons.gui.game_control.ILoadoutController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILoadoutController.clearInteractor (Runtime class dictionary)
- skeletons.gui.game_control.IW2GTGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IW2GTGameController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IW2GTGameController.isEnabledByServer (Runtime property descriptor)
- skeletons.gui.game_control.IW2GTGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IW2GTGameController.getProgress (Runtime class dictionary)
- skeletons.gui.game_control.IW2GTGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IW2GTGameController.saveProgress (Runtime class dictionary)
- skeletons.gui.game_control.IW2GTGameController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IW2GTGameController.isEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IW2GTGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IW2GTGameController.getTips (Runtime class dictionary)
- skeletons.gui.game_control.IW2GTGameController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IW2GTGameController.w2gtConfig (Runtime property descriptor)
- skeletons.gui.game_control.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getStartTime (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getGoldReserve (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getState (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.hasSubscription (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getExpiryTime (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getTier (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IWotPlusController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRateWithDiscounts - **INHERITS** -> skeletons.gui.game_control.IExchangeRate (Runtime class __bases__)
- skeletons.gui.game_control.IExchangeRateWithDiscounts - **INHERITS** -> skeletons.gui.game_control.IExchangeRateWithDiscountsOperations (Runtime class __bases__)
- skeletons.gui.game_control.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRateWithDiscounts.bestPersonalDiscount (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRateWithDiscounts.exchangeDiscountPercent (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts - **DECLARES_METHOD** -> skeletons.gui.game_control.IExchangeRateWithDiscounts.fini (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRateWithDiscounts.commonServerDiscountRate (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts - **DECLARES_METHOD** -> skeletons.gui.game_control.IExchangeRateWithDiscounts.init (Runtime class dictionary)
- skeletons.gui.game_control.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRateWithDiscounts.discountRate (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRateWithDiscounts.discountInfo (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IExchangeRateWithDiscounts.unlimitedDiscountRate (Runtime property descriptor)
- skeletons.gui.game_control.IExchangeRateWithDiscounts - **DECLARES_METHOD** -> skeletons.gui.game_control.IExchangeRateWithDiscounts.isDiscountAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IFadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IFadingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFadingController.hide (Runtime class dictionary)
- skeletons.gui.game_control.IFadingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IFadingController.show (Runtime class dictionary)
- skeletons.gui.game_control.IAwardController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IOverlayController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IOverlayController - **DECLARES_METHOD** -> skeletons.gui.game_control.IOverlayController.waitShow (Runtime class dictionary)
- skeletons.gui.game_control.IOverlayController - **DECLARES_METHOD** -> skeletons.gui.game_control.IOverlayController.setOverlayState (Runtime class dictionary)
- skeletons.gui.game_control.IOverlayController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IOverlayController.isActive (Runtime property descriptor)
- skeletons.gui.game_control.IEasyTankEquipController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IEasyTankEquipController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IEasyTankEquipController.config (Runtime property descriptor)
- skeletons.gui.game_control.IEasyTankEquipController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.useStats (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILootBoxSystemController.eventNames (Runtime property descriptor)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.setSetting (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getSetting (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.isActive (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getBox (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.ILootBoxSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- skeletons.gui.game_control.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameController.onLobbyStarted (Runtime class dictionary)
- skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameController.fini (Runtime class dictionary)
- skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameController.init (Runtime class dictionary)
- skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameController.onConnected (Runtime class dictionary)
- skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameController.onServerReplayExiting (Runtime class dictionary)
- skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameController.onDisconnected (Runtime class dictionary)
- skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameController.onServerReplayEntering (Runtime class dictionary)
- skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameController.onLobbyInited (Runtime class dictionary)
- skeletons.gui.game_control.IGiftSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IGiftSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGiftSystemController.getSettings (Runtime class dictionary)
- skeletons.gui.game_control.IGiftSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGiftSystemController.getEventHub (Runtime class dictionary)
- skeletons.gui.game_control.IGiftSystemController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGiftSystemController.requestWebState (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IPromoController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPromoController.showPromo (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPromoController.setNewTeaserData (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IPromoController.isPromoOpen (Runtime property descriptor)
- skeletons.gui.game_control.IPromoController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPromoController.subscribePresenter (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPromoController.isTeaserOpen (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPromoController.unsubscribePresenter (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPromoController.isActive (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPromoController.getPromoCount (Runtime class dictionary)
- skeletons.gui.game_control.IPromoController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPromoController.showFieldPost (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IGraphicsOptimizationController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGraphicsOptimizationController.unregisterOptimizationArea (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGraphicsOptimizationController.updateOptimizationArea (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGraphicsOptimizationController.updateConfig (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGraphicsOptimizationController.isOptimizationAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGraphicsOptimizationController.registerOptimizationArea (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGraphicsOptimizationController.getConfig (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGraphicsOptimizationController.getEnable (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGraphicsOptimizationController.switchOptimizationEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IGraphicsOptimizationController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGraphicsOptimizationController.isOptimizationEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.isValid (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.reset (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IMapsTrainingController.preferences (Runtime property descriptor)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.onExit (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.onEnter (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.getConfig (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- skeletons.gui.game_control.IMapsTrainingController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getPrevCategoryData (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getPrevTrophy (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.setPrevTrophy (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getProgress (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getTrophiesAchievements (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.setPrevCategoryData (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getShowHint (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.setShowHint (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getCurrentScore (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getTotalScore (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getAchievementByID (Runtime class dictionary)
- skeletons.gui.game_control.IAchievementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IAchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- skeletons.gui.game_control.IClanNotificationController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IClanNotificationController - **DECLARES_METHOD** -> skeletons.gui.game_control.IClanNotificationController.getCounters (Runtime class dictionary)
- skeletons.gui.game_control.IClanNotificationController - **DECLARES_METHOD** -> skeletons.gui.game_control.IClanNotificationController.setCounters (Runtime class dictionary)
- skeletons.gui.game_control.IClanNotificationController - **DECLARES_METHOD** -> skeletons.gui.game_control.IClanNotificationController.resetCounters (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILiveOpsWebEventsController.eventStart (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILiveOpsWebEventsController.eventState (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.ILiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- skeletons.gui.game_control.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.ILiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IEpicBattleMetaGameController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IGameSessionController.sessionDuration (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameSessionController.getKickAtTime (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IGameSessionController.isParentControlActive (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IGameSessionController.battlesCount (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IGameSessionController.lastBanMsg (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_METHOD** -> skeletons.gui.game_control.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- skeletons.gui.game_control.IGameSessionController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IGameSessionController.isAdult (Runtime property descriptor)
- skeletons.gui.game_control.IBlurEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_control.IBlurEffect - **DECLARES_METHOD** -> skeletons.gui.game_control.IBlurEffect.fini (Runtime class dictionary)
- skeletons.gui.game_control.IBlurEffect - **DECLARES_METHOD** -> skeletons.gui.game_control.IBlurEffect.disable (Runtime class dictionary)
- skeletons.gui.game_control.IBlurEffect - **DECLARES_METHOD** -> skeletons.gui.game_control.IBlurEffect.enable (Runtime class dictionary)
- skeletons.gui.game_control.IBlurEffect - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IBlurEffect.config (Runtime property descriptor)
- skeletons.gui.game_control.IBlurEffect - **DECLARES_METHOD** -> skeletons.gui.game_control.IBlurEffect.updateConfig (Runtime class dictionary)
- skeletons.gui.game_control.IBlurController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IBlurController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBlurController.createBlur (Runtime class dictionary)
- skeletons.gui.game_control.IBlurController - **DECLARES_METHOD** -> skeletons.gui.game_control.IBlurController.getSettingsByAlias (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IWinbackController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWinbackController.parseOfferToken (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWinbackController.isFinished (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IWinbackController.winbackPromoURL (Runtime property descriptor)
- skeletons.gui.game_control.IWinbackController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWinbackController.getQuestType (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWinbackController.getQuestIdx (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IWinbackController.winbackConfig (Runtime property descriptor)
- skeletons.gui.game_control.IWinbackController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWinbackController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IWinbackController.winbackQuests (Runtime property descriptor)
- skeletons.gui.game_control.IWinbackController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWinbackController.isWinbackQuest (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWinbackController.isPromoEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWinbackController.isModeAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IWinbackController - **DECLARES_METHOD** -> skeletons.gui.game_control.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IInternalLinksController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IInternalLinksController - **DECLARES_METHOD** -> skeletons.gui.game_control.IInternalLinksController.getURL (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.isFrozen (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.isProgressionActive (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7LightController.battleModifiers (Runtime property descriptor)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7LightController.isOffline (Runtime property descriptor)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IComp7LightController.isBanned (Runtime property descriptor)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.isEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.isModePrbActive (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.isAvailable (Runtime class dictionary)
- skeletons.gui.game_control.IComp7LightController - **DECLARES_METHOD** -> skeletons.gui.game_control.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- skeletons.gui.game_control.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IHangarGuiController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- skeletons.gui.game_control.IHangarGuiController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- skeletons.gui.game_control.IHangarGuiController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- skeletons.gui.game_control.IHangarGuiController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IHangarGuiController.sfController (Runtime property descriptor)
- skeletons.gui.game_control.IHangarGuiController - **DECLARES_METHOD** -> skeletons.gui.game_control.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- skeletons.gui.game_control.IHangarGuiController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- skeletons.gui.game_control.IHangarGuiController - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- skeletons.gui.game_control.ICraftmachineController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.ICraftmachineController - **DECLARES_METHOD** -> skeletons.gui.game_control.ICraftmachineController.getModuleName (Runtime class dictionary)
- skeletons.gui.game_control.IAOGASController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.isInCoolDown (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getPrbEntity (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.isInSearch (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getSquadManStates (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.canStartSearch (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.cancelSearch (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.createPlatoon (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.destroyUI (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.leavePlatoon (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.isInQueue (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.startSearch (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getChannelController (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getPopoverParams (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.setPopoverParams (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.isInPlatoon (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getPermissions (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getFunctionalState (Runtime class dictionary)
- skeletons.gui.game_control.IPlatoonController - **DECLARES_METHOD** -> skeletons.gui.game_control.IPlatoonController.getQueueType (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IEntitlementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEntitlementsController.forceUpdateCache (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEntitlementsController.getGrantedEntitlementFromCache (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEntitlementsController.getBalanceEntitlementFromCache (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEntitlementsController.getConsumedEntitlementFromCache (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEntitlementsController.isCodesWasFailedInLastRequest (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEntitlementsController.isCacheInited (Runtime class dictionary)
- skeletons.gui.game_control.IEntitlementsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IEntitlementsController.updateCache (Runtime class dictionary)
- skeletons.gui.game_control.IExternalLinksController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IExternalLinksController - **DECLARES_METHOD** -> skeletons.gui.game_control.IExternalLinksController.getURL (Runtime class dictionary)
- skeletons.gui.game_control.IExternalLinksController - **DECLARES_METHOD** -> skeletons.gui.game_control.IExternalLinksController.externalAllowed (Runtime class dictionary)
- skeletons.gui.game_control.IExternalLinksController - **DECLARES_METHOD** -> skeletons.gui.game_control.IExternalLinksController.open (Runtime class dictionary)
- skeletons.gui.game_control.IReactiveCommunicationService - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IReactiveCommunicationService - **DECLARES_METHOD** -> skeletons.gui.game_control.IReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- skeletons.gui.game_control.IReactiveCommunicationService - **DECLARES_METHOD** -> skeletons.gui.game_control.IReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- skeletons.gui.game_control.IReactiveCommunicationService - **DECLARES_METHOD** -> skeletons.gui.game_control.IReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- skeletons.gui.game_control.IReactiveCommunicationService - **DECLARES_PROPERTY** -> skeletons.gui.game_control.IReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- skeletons.gui.game_control.IReactiveCommunicationService - **DECLARES_METHOD** -> skeletons.gui.game_control.IReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- skeletons.gui.game_control.IReactiveCommunicationService - **DECLARES_METHOD** -> skeletons.gui.game_control.IReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- skeletons.gui.game_control.IRTSBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IRTSBattlesController - **DECLARES_METHOD** -> skeletons.gui.game_control.IRTSBattlesController.isVisible (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_control.IMarathonEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMarathonEventsController.getMarathons (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMarathonEventsController.addMarathon (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMarathonEventsController.getTokensData (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMarathonEventsController.getMarathon (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMarathonEventsController.delMarathon (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMarathonEventsController.getPrefix (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- skeletons.gui.game_control.IMarathonEventsController - **DECLARES_METHOD** -> skeletons.gui.game_control.IMarathonEventsController.getQuestsData (Runtime class dictionary)