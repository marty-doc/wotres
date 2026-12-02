# last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter
- **Objects:** 312
- **Updated:** 2026-12-02 11:21:06

## Objects

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/vehicles_data_providers/ls_vehicle_inventory_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ActionsFactory", 
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "IBattlePassController", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILSController", 
    "ILSVehicleSelectionController", 
    "ILobbyContext", 
    "LSVehicleCarouselTooltipView", 
    "LSVehicleInventoryPresenter", 
    "PARTNERSHIP_TOKEN_NAME", 
    "R", 
    "REQ_CRITERIA", 
    "ROSTER_EXPIRATION_TOKEN_NAME", 
    "STORAGE_CONSTANTS", 
    "TelecomRentals", 
    "VehiclesInventoryModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "event_dispatcher", 
    "g_currentVehicle", 
    "getSupportedCurrentArenaBonusType", 
    "prbEntityProperty", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "selectModeVehicle", 
    "selectVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.selectModeVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleCarouselTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getVehicleStatus"
  ], 
  "bases": [
    "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleCarouselTooltipView._getVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleCarouselTooltipView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_LSVehicleInventoryPresenter__battlePass", 
    "_LSVehicleInventoryPresenter__getCurrentArenaBonusType", 
    "_LSVehicleInventoryPresenter__getTelecomRentStatus", 
    "_LSVehicleInventoryPresenter__isTelecomRentalsEnabled", 
    "_LSVehicleInventoryPresenter__lobbyContext", 
    "_LSVehicleInventoryPresenter__onBattlePassSettingsChanged", 
    "_LSVehicleInventoryPresenter__onBuySlot", 
    "_LSVehicleInventoryPresenter__onCacheResync", 
    "_LSVehicleInventoryPresenter__onGoBuyVehicle", 
    "_LSVehicleInventoryPresenter__onGoRecoverVehicle", 
    "_LSVehicleInventoryPresenter__onSelectVehicle", 
    "_LSVehicleInventoryPresenter__onTelecomPendingRentChanged", 
    "_LSVehicleInventoryPresenter__onTokensUpdated", 
    "_LSVehicleInventoryPresenter__onVehicleChanged", 
    "_LSVehicleInventoryPresenter__prbEntity", 
    "_LSVehicleInventoryPresenter__updateModel", 
    "_LSVehicleInventoryPresenter__updateSelectedModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getIsBpEntityValid", 
    "_itemsCache", 
    "_lsCtrl", 
    "_lsVehicleCtrl", 
    "_onLoading", 
    "createToolTipContent", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getCurrentArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getTelecomRentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__isTelecomRentalsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBattlePassSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBuySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoBuyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoRecoverVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTelecomPendingRentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateSelectedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._getIsBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.PARTNERSHIP_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom_partnership_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ROSTER_EXPIRATION_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom_roster_expiration_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.STORAGE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_lobbyContext", 
    "_onCmdResponseReceived", 
    "getAvailableRentCount", 
    "getRentsPending", 
    "getRosterExpirationTime", 
    "getTotalRentCount", 
    "hasPartnership", 
    "isActive", 
    "isBlocked", 
    "itemsCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetRentsPending", 
    "setAccount", 
    "setRentPending", 
    "setRentalTokensDev", 
    "simulateRentTank", 
    "synchronize", 
    "togglePartnership"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals._onCmdResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getAvailableRentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getRentsPending

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getRosterExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getTotalRentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.hasPartnership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.isBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.resetRentsPending

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.setRentPending

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.setRentalTokensDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.simulateRentTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.togglePartnership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partnershipState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "NO_VEHICLE_ID", 
    "PAUSED", 
    "PENDING", 
    "READY_TO_SELECT", 
    "_initialize", 
    "getBpEntityValid", 
    "getBpStatus", 
    "getCurrentVehicleIntCD", 
    "getCurrentVehicleInventoryId", 
    "getDefaultSlotPrice", 
    "getFreeSlotsCount", 
    "getHasDiscont", 
    "getRecoverableVehicleCount", 
    "getSlotPrice", 
    "getSlotPriceCurrency", 
    "getTelecomRentStatus", 
    "onBuySlot", 
    "onGoBuyVehicle", 
    "onGoRecoverVehicle", 
    "onSelect", 
    "onSelectTelecomRentalVehicle", 
    "setBpEntityValid", 
    "setBpStatus", 
    "setCurrentVehicleIntCD", 
    "setCurrentVehicleInventoryId", 
    "setDefaultSlotPrice", 
    "setFreeSlotsCount", 
    "setHasDiscont", 
    "setRecoverableVehicleCount", 
    "setSlotPrice", 
    "setSlotPriceCurrency", 
    "setTelecomRentStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getBpStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleInventoryId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getDefaultSlotPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getFreeSlotsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getHasDiscont

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getRecoverableVehicleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getSlotPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getSlotPriceCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getTelecomRentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setBpEntityValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setBpStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleInventoryId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setDefaultSlotPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setFreeSlotsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setHasDiscont

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setRecoverableVehicleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setSlotPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setSlotPriceCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setTelecomRentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent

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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.getSupportedCurrentArenaBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasExtra (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.activateChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getStylesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getRewardLogic (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.takeAllRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonNum (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isPaused (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFreePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isRareLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChapterExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isFinalLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSingleAward (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isValidBattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isHoliday (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isExtraChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isBought (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChapterActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.resetRentsPending (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals._onCmdResponseReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getRentsPending (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.setAccount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.hasPartnership (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.simulateRentTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getTotalRentCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.togglePartnership (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.setRentalTokensDev (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.isBlocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getRosterExpirationTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.synchronize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.isActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.setRentPending (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getAvailableRentCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.selectModeVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.activate (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.selectVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.deactivate (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.STORAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoBuyVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getTelecomRentStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoRecoverVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateSelectedModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getCurrentArenaBonusType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTelecomPendingRentChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBuySlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__isTelecomRentalsEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTokensUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleCarouselTooltipView - **INHERITS** -> gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleCarouselTooltipView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleCarouselTooltipView._getVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getBpEntityValid (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setDefaultSlotPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getRecoverableVehicleCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setTelecomRentStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getFreeSlotsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getSlotPriceCurrency (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getSlotPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setBpEntityValid (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getTelecomRentStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleIntCD (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setBpStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleInventoryId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleInventoryId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setHasDiscont (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setSlotPriceCurrency (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getDefaultSlotPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getBpStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setFreeSlotsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setRecoverableVehicleCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleIntCD (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getHasDiscont (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setSlotPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.NONE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.SHELL (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.SECRET (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.BADGE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.ALL (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter - **IMPORTS** -> BigWorld (Runtime module namespace reference)