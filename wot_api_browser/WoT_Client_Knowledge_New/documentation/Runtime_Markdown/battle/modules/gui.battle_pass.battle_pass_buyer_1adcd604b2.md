# gui.battle_pass.battle_pass_buyer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_pass.battle_pass_buyer
- **Objects:** 142
- **Updated:** 2026-12-02 11:04:23

## Objects

### gui.battle_pass.battle_pass_buyer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/battle_pass_buyer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BattlePassBuyer", 
    "BuyBattlePass", 
    "BuyBattlePassLevels", 
    "BuyBattlePassWithLevels", 
    "ChapterState", 
    "Currency", 
    "IBattlePassController", 
    "IItemsCache", 
    "ISoundEventChecker", 
    "SystemMessages", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "decorators", 
    "dependency", 
    "first", 
    "logging", 
    "showBuyGoldForBattlePass", 
    "showBuyGoldForBattlePassLevels", 
    "showExchangeXPWindow", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattlePassBuyer__battlePass", 
    "_BattlePassBuyer__buyBattlePass", 
    "_BattlePassBuyer__buyBattlePassLevels", 
    "_BattlePassBuyer__buyBattlePassWithLevels", 
    "_BattlePassBuyer__itemsCache", 
    "_BattlePassBuyer__soundEventChecker", 
    "buyBP", 
    "buyBPWithLevels", 
    "buyLevels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer._BattlePassBuyer__buyBattlePass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BattlePassBuyer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer._BattlePassBuyer__buyBattlePassLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BattlePassBuyer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer._BattlePassBuyer__buyBattlePassWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BattlePassBuyer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer.buyBP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BattlePassBuyer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer.buyBPWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BattlePassBuyer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer.buyLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BattlePassBuyer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.BuyBattlePass

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuyBattlePass__battlePass", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.BuyBattlePass._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BuyBattlePass"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.battle_pass_buyer.BuyBattlePass._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BuyBattlePass"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuyBattlePassWithLevels__battlePass", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_buyer.ChapterState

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.ChapterState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.ChapterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.Currency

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_pass.battle_pass_buyer.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_buyer.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_buyer.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_buyer.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.battle_pass_buyer.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.ISoundEventChecker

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

### gui.battle_pass.battle_pass_buyer.ISoundEventChecker.lockPlayingSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.ISoundEventChecker"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.battle_pass_buyer.ISoundEventChecker.unlockPlayingSounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_buyer.ISoundEventChecker"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.battle_pass_buyer._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_pass.battle_pass_buyer.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_pass.battle_pass_buyer.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.showBuyGoldForBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.showBuyGoldForBattlePassLevels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_buyer.showExchangeXPWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (needXP=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_pass.battle_pass_buyer.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.battle_pass.battle_pass_buyer.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.ChapterState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.ChapterState - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.ChapterState._member_type_ (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BuyBattlePass - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.BuyBattlePass - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.BuyBattlePass._request (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BuyBattlePass - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.BuyBattlePass._errorHandler (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.battle_pass.battle_pass_buyer.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.Currency - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.Currency.currencyExternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.Currency - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.Currency.currencyInternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.Currency - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.Currency.convertExternal (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_buyer.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_pass.battle_pass_buyer.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_buyer.IItemsCache.items (Runtime property descriptor)
- gui.battle_pass.battle_pass_buyer.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_buyer.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_pass.battle_pass_buyer.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IItemsCache.update (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IItemsCache.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IItemsCache.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels._request (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels._errorHandler (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels._request (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels._errorHandler (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.BattlePassBuyer.buyBPWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.BattlePassBuyer._BattlePassBuyer__buyBattlePassWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.BattlePassBuyer._BattlePassBuyer__buyBattlePass (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.BattlePassBuyer._BattlePassBuyer__buyBattlePassLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.BattlePassBuyer.buyBP (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.BattlePassBuyer.buyLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.battle_pass_buyer.ISoundEventChecker - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.ISoundEventChecker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.ISoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.ISoundEventChecker - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_buyer.ISoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.battle_pass_buyer - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)