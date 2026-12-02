# gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter
- **Objects:** 350
- **Updated:** 2026-12-02 11:12:21

## Objects

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "DEFAULT_PRESTIGE", 
    "EVENT_BUS_SCOPE", 
    "IBattlePassController", 
    "IItemsCache", 
    "IPlatoonController", 
    "IRentalsController", 
    "IRestBonusController", 
    "IWotPlusController", 
    "PRO_BOOSTED_VEHICLE", 
    "PRO_BOOST_PDATA_KEY", 
    "ProBoostUtils", 
    "R", 
    "RestBonusTooltip", 
    "SimpleTooltipContent", 
    "Vehicle", 
    "VehiclePointsTooltipView", 
    "VehicleStatisticModel", 
    "VehicleStatisticsModel", 
    "VehiclesStatisticsPresenter", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_prbCtrlEvents", 
    "getCurrentGrade", 
    "getVehiclePrestigeMap", 
    "isFreeXpReserveLimitReached", 
    "iteritems", 
    "itervalues", 
    "logging", 
    "mapGradeIDToUI", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.DEFAULT_PRESTIGE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "currentLevel", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "remainingPoints", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController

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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** User Interface, Vehicles, Battle Logic, Entities and Components

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** User Interface, Vehicles, Battle Logic, Entities and Components

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** User Interface, Vehicles, Battle Logic, Entities and Components

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Sound and Audio, Battle Logic, Entities and Components

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.PRO_BOOSTED_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehInvID

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.PRO_BOOST_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wotPlusProBoost

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ProBoostUtils

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_QUEUE_TYPE_TO_ARENA_BONUS_TYPES", 
    "isGameModeCompatibleForProBoost"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ProBoostUtils.isGameModeCompatibleForProBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ProBoostUtils"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.getCurrentGrade

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentLvl, vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.isFreeXpReserveLimitReached

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter - **EXPOSES_RUNTIME_INSTANCE** -> gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ProBoostUtils - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ProBoostUtils - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ProBoostUtils.isGameModeCompatibleForProBoost (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.restBonusQuests (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.getXpFactor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getRestBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setFromWotPlus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getMastery (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getBonusMultiplier (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setRestBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setMaxBpScore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setWinsCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setPrestigeType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setOwn3DStyle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getOwn3DStyle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getElite (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setBpSpecial (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getTooltipID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setNumberOfCrystalEarned (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setBonusMultiplier (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getInventoryId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setElite (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getStateLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getNumberOfCrystalEarnedType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getWinsCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setBpProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getMaxBpScore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setMastery (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getNumberOfCrystalEarned (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getXp (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getPrestigeGrade (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getIsFreeXpLimitReached (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getBpSpecial (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getBpProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setProBoostActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setPrestigeLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getPrestigeType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setStateLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getProBoostActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getFromWotPlus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setInventoryId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setPrestigeGrade (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setIsFreeXpLimitReached (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setXp (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setTooltipID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getPrestigeLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel.setStatistics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel.getStatistics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel.getStatisticsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)