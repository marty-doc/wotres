# last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter
- **Objects:** 350
- **Updated:** 2026-12-02 11:21:07

## Objects

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_statistics_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "DEFAULT_PRESTIGE", 
    "IBattlePassController", 
    "IItemsCache", 
    "IPlatoonController", 
    "IRentalsController", 
    "LSVehiclesStatisticsPresenter", 
    "R", 
    "SimpleTooltipContent", 
    "Vehicle", 
    "VehiclePointsTooltipView", 
    "VehicleStatisticModel", 
    "VehicleStatisticsModel", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_prbCtrlEvents", 
    "getCurrentGrade", 
    "getLSVehicleStatus", 
    "getVehiclePrestigeMap", 
    "logging", 
    "mapGradeIDToUI", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.DEFAULT_PRESTIGE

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController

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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** User Interface, Vehicles, Battle Logic, Entities and Components

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** User Interface, Vehicles, Battle Logic, Entities and Components

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** User Interface, Vehicles, Battle Logic, Entities and Components

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Sound and Audio, Battle Logic, Entities and Components

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Turrets and Guns

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter - **EXPOSES_RUNTIME_INSTANCE** -> gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut (Instance found in module global namespace)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.hasExtra (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSeasonID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.activateChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getStylesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getRewardLogic (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.takeAllRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSeasonNum (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isPaused (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getFreePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isRareLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isChapterExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getLevelProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getLevelPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isFinalLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSingleAward (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isValidBattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isHoliday (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isExtraChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isBought (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isChapterActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.isVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IBattlePassController.getRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.typeDescr (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoReturn (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasTurrets (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._calcSellPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.roleLabel (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.radio (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRentPromotion (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.lastCrew (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._getShortInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isGroupReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getExtraIconInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.roleActions (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.consumables (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentalIsActive (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.searchableShortUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.settings (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.gun (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.initCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRestoreAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getAnchors (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__createModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.clanLock (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.optDevices (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.postProgression (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.installPostProgressionItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isPostProgressionExists (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isWheeledTech (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.tags (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._buildCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.searchableUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isSelected (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isPostProgressionActive (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.mayRent (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getNewC11nItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasNationGroup (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.miscAttrs (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.setOutfits (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getOutfitComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isPurchased (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoRepair (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.chassis (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoLoadFull (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.typeBigIconResource (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.bonuses (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._compare (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isTelecomRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.buyPrices (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isStorageHidden (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.canSell (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.tradeOffPrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isWotPlus (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.checkUndamagedState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.turret (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isInBattle (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getGUIEmblemID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.lock (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCollectible (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.type (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.engine (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rotationGroupIdx (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isInUnit (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.iconContour (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getPerfectCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.battleBoosters (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.repairCost (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.canNotBeSold (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.setupLayouts (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getMechanics (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isSeasonRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.discountPercentage (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isEarnCrystals (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasConsumables (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAwaitingBattle (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._parserOptDevs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.roleActionsLabels (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isReadyToFight (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isScout (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRoleSlotExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.restorePrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getSimilarCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isFreeXpReserve (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasBonusCamo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.typeOfLockingArena (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rotationGroupNum (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCrewLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.longUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isXPToTman (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.setCustomState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoEquipFull (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAmmoEmpty (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasStyle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.typeUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasBattleTurrets (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.currentSeasonRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.clearCustomState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentLeftTime (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.mayPurchase (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isFavorite (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.iconSmall (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasLockMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isObserver (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRecentlyRestored (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasRentPackages (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.unlockedBy (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.canTradeIn (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isExternalRent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isBroken (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.maxRentDuration (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.crew (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRented (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoEquip (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isSecret (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.ammoMinSize (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCrewHidden (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRestorePossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.iconUniqueLight (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.postProgressionAvailability (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.dailyXPFactor (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentCompensation (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getUnlocksDescr (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isPremiumIGR (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.name (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isTelecomDealOver (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.level (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.canTradeOff (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasOptionalDevices (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getRentPackage (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isPreviewAllowed (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoRentStyle (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isPremium (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasLimitedRestore (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isFreeExchange (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.groupIDs (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isTelecom (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentExpiryTime (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentLeftBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isUnique (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isTradeInAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasModulesToSelect (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.health (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.setCustomOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.invID (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentalIsOver (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.ammoMaxSize (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentLeftWins (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRentable (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasShells (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._getDescriptor (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.createAppliedOutfits (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isFullyElite (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.modules (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.outfits (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getCrewWithSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isDisabledForBuy (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.iconUnique (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.minRentDuration (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAmmoFull (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getShopIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoLoad (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.xp (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasDisclaimer (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isInPrebattle (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCustomStateSet (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.clearPostProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.shells (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isDisabled (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.mayRestore (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRentAvailable (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isCrewFull (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._mayPurchase (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAlive (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._parseCompDescr (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.compactDescr (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.battleAbilities (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isElite (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isUnrecoverable (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOutfitLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.fuelTank (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.fullDescription (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentPackages (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.copyCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getDisclaimerTag (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.crewIndices (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._sortByType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.hasCrew (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isEquipmentLocked (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getCustomState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.calcCrewBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.activeInNationGroup (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.modelState (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.role (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isModeHidden (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.minRentPrice (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRoleSlotActive (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.icon (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.userName (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getOutfit (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.installPostProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.shortUserName (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.rentExpiryState (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.getBonusCamo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.Vehicle.isRotationApplied (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IRentalsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IRentalsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IRentalsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IRentalsController.filterRentPackages (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.SimpleTooltipContent - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.SimpleTooltipContent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.SimpleTooltipContent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.SimpleTooltipContent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.SimpleTooltipContent.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getRestBonusEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setFromWotPlus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getMastery (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setIntCD (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getBonusMultiplier (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setRestBonusEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getBattlesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setMaxBpScore (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setWinsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setPrestigeType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setOwn3DStyle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getOwn3DStyle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getElite (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setBpSpecial (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getTooltipID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setNumberOfCrystalEarned (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setBonusMultiplier (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getInventoryId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setElite (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getStateLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getNumberOfCrystalEarnedType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getWinsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setBpProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getMaxBpScore (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setMastery (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getNumberOfCrystalEarned (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getXp (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getIntCD (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getPrestigeGrade (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getIsFreeXpLimitReached (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getBpSpecial (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getBpProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setProBoostActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setPrestigeLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getPrestigeType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setStateLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getProBoostActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getFromWotPlus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setInventoryId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setBattlesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setPrestigeGrade (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setIsFreeXpLimitReached (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setXp (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.setTooltipID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticModel.getPrestigeLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__fillVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onBPVehiclesPointsUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onUpdateVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__updateVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__getVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__convertToStatisticsModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.LSVehiclesStatisticsPresenter._LSVehiclesStatisticsPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticsModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticsModel.setStatistics (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticsModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticsModel.getStatistics (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticsModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticsModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticsModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehicleStatisticsModel.getStatisticsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehiclePointsTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehiclePointsTooltipView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehiclePointsTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehiclePointsTooltipView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.VehiclePointsTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_statistics_presenter.IPlatoonController.getQueueType (Runtime class dictionary)