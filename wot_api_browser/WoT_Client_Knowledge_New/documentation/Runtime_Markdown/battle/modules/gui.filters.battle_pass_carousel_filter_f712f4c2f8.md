# gui.filters.battle_pass_carousel_filter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.filters.battle_pass_carousel_filter
- **Objects:** 169
- **Updated:** 2026-12-02 11:05:04

## Objects

### gui.filters.battle_pass_carousel_filter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/filters/battle_pass_carousel_filter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLEPASS_CAROUSEL_FILTER_CLIENT_1", 
    "BattlePassCarouselFilter", 
    "BattlePassCriteriesGroup", 
    "BattlePassFilterConsts", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_CLIENT_1", 
    "CarouselFilter", 
    "CustomizationCriteriesGroup", 
    "EventCriteriesGroup", 
    "IBattlePassController", 
    "REQ_CRITERIA", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.BATTLEPASS_CAROUSEL_FILTER_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BATTLEPASS_CAROUSEL_FILTER_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.BATTLEPASS_CAROUSEL_FILTER_CLIENT_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BATTLEPASS_CAROUSEL_FILTER_CLIENT_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassCarouselFilter__battlePassController", 
    "load", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassCriteriesGroup__addGeneralBattlePassCriteria", 
    "_BattlePassCriteriesGroup__battlePassController", 
    "_BattlePassCriteriesGroup__isCommonProgression", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CustomizationCriteriesGroup"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__addGeneralBattlePassCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__isCommonProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.BattlePassFilterConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FILTERS_KEYS", 
    "FILTER_KEY_COMMON", 
    "FILTER_KEY_SEASON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CAROUSEL_FILTER_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CAROUSEL_FILTER_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CAROUSEL_FILTER_2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CAROUSEL_FILTER_2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CAROUSEL_FILTER_3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CAROUSEL_FILTER_3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CAROUSEL_FILTER_CLIENT_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CAROUSEL_FILTER_CLIENT_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CarouselFilter__getCurrentVehicleClasses", 
    "_CarouselFilter__resetRoles", 
    "_getFromServerStorage", 
    "_saveToServer", 
    "_setCriteriaGroups", 
    "load", 
    "save", 
    "settingsCore", 
    "switch"
  ], 
  "bases": [
    "gui.filters.carousel_filter._CarouselFilter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CarouselFilter._CarouselFilter__getCurrentVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.filters.battle_pass_carousel_filter.CarouselFilter._CarouselFilter__resetRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CarouselFilter._getFromServerStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultFilters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CarouselFilter._saveToServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CarouselFilter._setCriteriaGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CarouselFilter.switch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_setCanInstallAttachmentsCriteria", 
    "_setOwn3DStyleCriteria", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.RoleCriteriesGroup"
  ]
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup._setCanInstallAttachmentsCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup._setOwn3DStyleCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables, User Interface

### gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.filters.battle_pass_carousel_filter.EventCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.EventCriteriesGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.EventCriteriesGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.EventCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.EventCriteriesGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.battle_pass_carousel_filter.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.battle_pass_carousel_filter.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

## Relationships

- gui.filters.battle_pass_carousel_filter.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isPaused (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getState (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isActive (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isBought (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.isVisible (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter - **INHERITS** -> gui.filters.carousel_filter._CarouselFilter (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.CarouselFilter.load (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.CarouselFilter._CarouselFilter__resetRoles (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.CarouselFilter._CarouselFilter__getCurrentVehicleClasses (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.CarouselFilter._getFromServerStorage (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.CarouselFilter._setCriteriaGroups (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.CarouselFilter.switch (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.CarouselFilter._saveToServer (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.CarouselFilter.save (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.filters.battle_pass_carousel_filter.EventCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.EventCriteriesGroup - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.EventCriteriesGroup.update (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.EventCriteriesGroup - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.EventCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.RoleCriteriesGroup (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup._setOwn3DStyleCriteria (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup.update (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup._setCanInstallAttachmentsCriteria (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.BattlePassFilterConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter.load (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter.save (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.CustomizationCriteriesGroup (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__addGeneralBattlePassCriteria (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__isCommonProgression (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup - **DECLARES_METHOD** -> gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup.update (Runtime class dictionary)