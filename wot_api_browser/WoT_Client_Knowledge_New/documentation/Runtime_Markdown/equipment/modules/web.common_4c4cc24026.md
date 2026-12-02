# web.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/web.common
- **Objects:** 216
- **Updated:** 2026-12-02 11:23:40

## Objects

### web.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ChapterState", 
    "Currency", 
    "IBattlePassController", 
    "IItemsCache", 
    "IStatsRequester", 
    "IWalletController", 
    "WalletController", 
    "_BATTLE_PASS_CHAPTER_STATE_NAME", 
    "absolute_import", 
    "dependency", 
    "formatBalance", 
    "formatBattlePassInfo", 
    "formatWalletCurrencyStatuses", 
    "typing"
  ]
}

### web.common.ChapterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOT_STARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### web.common.ChapterState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.ChapterState"
}

### web.common.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Progression and Economy

### web.common.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.Currency"
}

**Additional Topics:** Localization and Text, Progression and Economy

### web.common.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.Currency"
}

**Additional Topics:** Progression and Economy

### web.common.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.Currency"
}

**Additional Topics:** Progression and Economy

### web.common.IBattlePassController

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

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Resources and Configuration

### web.common.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components

### web.common.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### web.common.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Localization and Text

### web.common.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Store and Purchases

### web.common.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Store and Purchases

### web.common.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Resources and Configuration

### web.common.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### web.common.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### web.common.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### web.common.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### web.common.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Resources and Configuration

### web.common.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### web.common.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### web.common.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### web.common.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### web.common.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Vehicles

### web.common.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components

### web.common.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Store and Purchases

### web.common.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### web.common.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components

### web.common.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Store and Purchases

### web.common.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Vehicles

### web.common.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### web.common.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components

### web.common.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Vehicles

### web.common.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy, Store and Purchases

### web.common.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Progression and Economy

### web.common.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### web.common.IItemsCache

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

### web.common.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IItemsCache"
}

**Additional Topics:** Vehicles

### web.common.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IItemsCache"
}

### web.common.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IItemsCache"
}

### web.common.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IItemsCache"
}

### web.common.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IItemsCache"
}

### web.common.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IItemsCache"
}

### web.common.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IItemsCache"
}

**Additional Topics:** Client-Server Communication

### web.common.IStatsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "SPA", 
    "accountDossier", 
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "actualBpcoin", 
    "actualCredits", 
    "actualCrystal", 
    "actualEquipCoin", 
    "actualEventCoin", 
    "actualFreeXP", 
    "actualGold", 
    "actualMoney", 
    "additionalXPCache", 
    "applyAdditionalWoTPlusXPCount", 
    "applyAdditionalXPCount", 
    "attributes", 
    "bpcoin", 
    "clanDBID", 
    "clanInfo", 
    "credits", 
    "crystal", 
    "dailyAppliedAdditionalXP", 
    "dailyPlayHours", 
    "denunciationsLeft", 
    "dummySessionStats", 
    "dynamicCurrencies", 
    "eliteVehicles", 
    "entitlements", 
    "equipCoin", 
    "eventCoin", 
    "freeTankmenLeft", 
    "freeVehiclesLeft", 
    "freeXP", 
    "getABGroup", 
    "getCacheValue", 
    "getDailyTimeLimits", 
    "getDynamicMoney", 
    "getMapsBlackList", 
    "getMaxResearchedLevel", 
    "getMaxResearchedLevelByNations", 
    "getMoneyExt", 
    "getPlayTimeLimits", 
    "getWeeklyTimeLimits", 
    "getWeeklyVehicleCrystals", 
    "globalRating", 
    "globalVehicleLocks", 
    "gold", 
    "initialUnlocks", 
    "isActivePremium", 
    "isAnonymousRestricted", 
    "isEmergencyModeEnabled", 
    "isPremium", 
    "isResourcesConsumptionAllowed", 
    "isSsrPlayEnabled", 
    "isTeamKiller", 
    "luiVersion", 
    "money", 
    "multipliedRankedVehicles", 
    "multipliedVehicles", 
    "oldVehInvIDs", 
    "piggyBank", 
    "playLimits", 
    "postProgressionXP", 
    "premiumInfo", 
    "prestigeMilestonesAchieved", 
    "restrictions", 
    "tankmenBerthsCount", 
    "todayPlayHours", 
    "totalPremiumExpiryTime", 
    "unlocks", 
    "vehicleSellsLeft", 
    "vehicleSlots", 
    "vehicleTypeLocks", 
    "vehiclesXPs"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.SPA

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.accountDossier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.activePremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Store and Purchases

### web.common.IStatsRequester.activePremiumType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Store and Purchases

### web.common.IStatsRequester.actualBpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.actualCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Progression and Economy

### web.common.IStatsRequester.actualCrystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.actualEquipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.actualEventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Missions and Objectives

### web.common.IStatsRequester.actualFreeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.actualGold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.actualMoney

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.additionalXPCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.applyAdditionalWoTPlusXPCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.applyAdditionalXPCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.attributes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, XML and Game Configuration

### web.common.IStatsRequester.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.clanDBID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.clanInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Progression and Economy

### web.common.IStatsRequester.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.dailyAppliedAdditionalXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.dailyPlayHours

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.denunciationsLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.dummySessionStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.dynamicCurrencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.eliteVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### web.common.IStatsRequester.entitlements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Missions and Objectives

### web.common.IStatsRequester.freeTankmenLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### web.common.IStatsRequester.freeVehiclesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### web.common.IStatsRequester.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.getABGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.getDailyTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.getDynamicMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.getMapsBlackList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.getMaxResearchedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Progression and Economy

### web.common.IStatsRequester.getMaxResearchedLevelByNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Progression and Economy

### web.common.IStatsRequester.getMoneyExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.getPlayTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.getWeeklyTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.getWeeklyVehicleCrystals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### web.common.IStatsRequester.globalRating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.globalVehicleLocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### web.common.IStatsRequester.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.initialUnlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.isActivePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checkPremiumType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Store and Purchases

### web.common.IStatsRequester.isAnonymousRestricted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.isEmergencyModeEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Store and Purchases

### web.common.IStatsRequester.isResourcesConsumptionAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.isSsrPlayEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.luiVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.money

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.multipliedRankedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Missions and Objectives, Vehicles

### web.common.IStatsRequester.multipliedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### web.common.IStatsRequester.oldVehInvIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.piggyBank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.playLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.postProgressionXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Progression and Economy

### web.common.IStatsRequester.premiumInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Store and Purchases

### web.common.IStatsRequester.prestigeMilestonesAchieved

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.restrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.tankmenBerthsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### web.common.IStatsRequester.todayPlayHours

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.totalPremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Store and Purchases

### web.common.IStatsRequester.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### web.common.IStatsRequester.vehicleSellsLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### web.common.IStatsRequester.vehicleSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### web.common.IStatsRequester.vehicleTypeLocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### web.common.IStatsRequester.vehiclesXPs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IStatsRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### web.common.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components

### web.common.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface

### web.common.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IWalletController"
}

**Additional Topics:** Entities and Components

### web.common.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IWalletController"
}

**Additional Topics:** Entities and Components

### web.common.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IWalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components

### web.common.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.IWalletController"
}

**Additional Topics:** Entities and Components

### web.common.WalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "STATUS", 
    "_WalletController__checkStatus", 
    "_WalletController__clearCallback", 
    "_WalletController__notify", 
    "_WalletController__onWalletStatusChanged", 
    "_WalletController__processCallback", 
    "_WalletController__processStatus", 
    "_WalletController__sendNotification", 
    "componentsStatuses", 
    "fini", 
    "init", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "itemsCache", 
    "onLobbyStarted", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IWalletController"
  ]
}

**Additional Topics:** Entities and Components

### web.common.WalletController.STATUS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components

### web.common.WalletController._WalletController__checkStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components

### web.common.WalletController._WalletController__clearCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers

### web.common.WalletController._WalletController__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components, Events and Handlers

### web.common.WalletController._WalletController__onWalletStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components

### web.common.WalletController._WalletController__processCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, Platform and System Integration

### web.common.WalletController._WalletController__processStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### web.common.WalletController._WalletController__sendNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### web.common.WalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components, User Interface

### web.common.WalletController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components

### web.common.WalletController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components

### web.common.WalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components

### web.common.WalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components

### web.common.WalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components

### web.common.WalletController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components

### web.common.WalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.common.WalletController"
}

**Additional Topics:** Entities and Components

### web.common.formatBalance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stats)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### web.common.formatBattlePassInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### web.common.formatWalletCurrencyStatuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

## Relationships

- web.common.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isDisabled (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.hasExtra (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getSeasonID (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getChapterIDs (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isEnabled (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.activateChapter (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getStylesConfig (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getRewardLogic (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getChapterState (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.takeAllRewards (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getSeasonNum (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getChapterIndex (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isPaused (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getFreePoints (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isRareLevel (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getState (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isChapterExists (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getLevelProgression (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getLevelPoints (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isFinalLevel (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getChapterConfig (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getSingleAward (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isCompleted (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isValidBattleType (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isHoliday (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isExtraChapter (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isActive (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isBought (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isChapterActive (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.isVisible (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- web.common.IBattlePassController - **DECLARES_METHOD** -> web.common.IBattlePassController.getRewardTypes (Runtime class dictionary)
- web.common.WalletController - **INHERITS** -> skeletons.gui.game_control.IWalletController (Runtime class __bases__)
- web.common.WalletController - **DECLARES_METHOD** -> web.common.WalletController.STATUS (Runtime class dictionary)
- web.common.WalletController - **DECLARES_PROPERTY** -> web.common.WalletController.status (Runtime property descriptor)
- web.common.WalletController - **DECLARES_METHOD** -> web.common.WalletController._WalletController__clearCallback (Runtime class dictionary)
- web.common.WalletController - **DECLARES_METHOD** -> web.common.WalletController._WalletController__checkStatus (Runtime class dictionary)
- web.common.WalletController - **DECLARES_PROPERTY** -> web.common.WalletController.isSyncing (Runtime property descriptor)
- web.common.WalletController - **DECLARES_METHOD** -> web.common.WalletController.fini (Runtime class dictionary)
- web.common.WalletController - **DECLARES_METHOD** -> web.common.WalletController._WalletController__processCallback (Runtime class dictionary)
- web.common.WalletController - **DECLARES_METHOD** -> web.common.WalletController._WalletController__processStatus (Runtime class dictionary)
- web.common.WalletController - **DECLARES_METHOD** -> web.common.WalletController._WalletController__onWalletStatusChanged (Runtime class dictionary)
- web.common.WalletController - **DECLARES_PROPERTY** -> web.common.WalletController.isNotAvailable (Runtime property descriptor)
- web.common.WalletController - **DECLARES_METHOD** -> web.common.WalletController._WalletController__notify (Runtime class dictionary)
- web.common.WalletController - **DECLARES_PROPERTY** -> web.common.WalletController.componentsStatuses (Runtime property descriptor)
- web.common.WalletController - **DECLARES_METHOD** -> web.common.WalletController.onLobbyStarted (Runtime class dictionary)
- web.common.WalletController - **DECLARES_METHOD** -> web.common.WalletController._WalletController__sendNotification (Runtime class dictionary)
- web.common.WalletController - **DECLARES_METHOD** -> web.common.WalletController.init (Runtime class dictionary)
- web.common.WalletController - **DECLARES_PROPERTY** -> web.common.WalletController.isAvailable (Runtime property descriptor)
- web.common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.common.IStatsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.isSsrPlayEnabled (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_METHOD** -> web.common.IStatsRequester.getDynamicMoney (Runtime class dictionary)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.gold (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.actualBpcoin (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_METHOD** -> web.common.IStatsRequester.getABGroup (Runtime class dictionary)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.money (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.freeVehiclesLeft (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.dynamicCurrencies (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_METHOD** -> web.common.IStatsRequester.getMoneyExt (Runtime class dictionary)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.premiumInfo (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.equipCoin (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.vehicleSlots (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.isAnonymousRestricted (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.vehiclesXPs (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.vehicleSellsLeft (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.SPA (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_METHOD** -> web.common.IStatsRequester.getWeeklyVehicleCrystals (Runtime class dictionary)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.luiVersion (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.actualEquipCoin (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.freeXP (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.bpcoin (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.dailyPlayHours (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.globalRating (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.actualCredits (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_METHOD** -> web.common.IStatsRequester.getPlayTimeLimits (Runtime class dictionary)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.todayPlayHours (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.accountDossier (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.crystal (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.multipliedVehicles (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_METHOD** -> web.common.IStatsRequester.getWeeklyTimeLimits (Runtime class dictionary)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.eliteVehicles (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.playLimits (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.additionalXPCache (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.tankmenBerthsCount (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.globalVehicleLocks (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.denunciationsLeft (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.freeTankmenLeft (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.dailyAppliedAdditionalXP (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.actualCrystal (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_METHOD** -> web.common.IStatsRequester.getDailyTimeLimits (Runtime class dictionary)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.applyAdditionalWoTPlusXPCount (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.activePremiumType (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_METHOD** -> web.common.IStatsRequester.isActivePremium (Runtime class dictionary)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.dummySessionStats (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.actualMoney (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.vehicleTypeLocks (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.isResourcesConsumptionAllowed (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.activePremiumExpiryTime (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.oldVehInvIDs (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.actualGold (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.entitlements (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_METHOD** -> web.common.IStatsRequester.getCacheValue (Runtime class dictionary)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.isPremium (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.clanInfo (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_METHOD** -> web.common.IStatsRequester.getMapsBlackList (Runtime class dictionary)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.postProgressionXP (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.credits (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.piggyBank (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.attributes (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_METHOD** -> web.common.IStatsRequester.getMaxResearchedLevelByNations (Runtime class dictionary)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.unlocks (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.isTeamKiller (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.restrictions (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.isEmergencyModeEnabled (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.eventCoin (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.prestigeMilestonesAchieved (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.multipliedRankedVehicles (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.totalPremiumExpiryTime (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.actualEventCoin (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_METHOD** -> web.common.IStatsRequester.getMaxResearchedLevel (Runtime class dictionary)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.actualFreeXP (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.clanDBID (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.initialUnlocks (Runtime property descriptor)
- web.common.IStatsRequester - **DECLARES_PROPERTY** -> web.common.IStatsRequester.applyAdditionalXPCount (Runtime property descriptor)
- web.common.ChapterState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- web.common.ChapterState - **DECLARES_METHOD** -> web.common.ChapterState._member_type_ (Runtime class dictionary)
- web.common.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.common.Currency - **DECLARES_METHOD** -> web.common.Currency.currencyExternalName (Runtime class dictionary)
- web.common.Currency - **DECLARES_METHOD** -> web.common.Currency.currencyInternalName (Runtime class dictionary)
- web.common.Currency - **DECLARES_METHOD** -> web.common.Currency.convertExternal (Runtime class dictionary)
- web.common.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.common.IItemsCache - **DECLARES_PROPERTY** -> web.common.IItemsCache.waitForSync (Runtime property descriptor)
- web.common.IItemsCache - **DECLARES_PROPERTY** -> web.common.IItemsCache.items (Runtime property descriptor)
- web.common.IItemsCache - **DECLARES_PROPERTY** -> web.common.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.common.IItemsCache - **DECLARES_METHOD** -> web.common.IItemsCache.update (Runtime class dictionary)
- web.common.IItemsCache - **DECLARES_METHOD** -> web.common.IItemsCache.fini (Runtime class dictionary)
- web.common.IItemsCache - **DECLARES_METHOD** -> web.common.IItemsCache.init (Runtime class dictionary)
- web.common.IItemsCache - **DECLARES_METHOD** -> web.common.IItemsCache.onDisconnected (Runtime class dictionary)
- web.common - **IMPORTS** -> typing (Runtime module namespace reference)
- web.common.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.common.IWalletController - **DECLARES_PROPERTY** -> web.common.IWalletController.status (Runtime property descriptor)
- web.common.IWalletController - **DECLARES_PROPERTY** -> web.common.IWalletController.componentsStatuses (Runtime property descriptor)
- web.common.IWalletController - **DECLARES_PROPERTY** -> web.common.IWalletController.isAvailable (Runtime property descriptor)
- web.common.IWalletController - **DECLARES_PROPERTY** -> web.common.IWalletController.isNotAvailable (Runtime property descriptor)
- web.common.IWalletController - **DECLARES_PROPERTY** -> web.common.IWalletController.isSyncing (Runtime property descriptor)