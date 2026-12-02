# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying
- **Objects:** 264
- **Updated:** 2026-12-02 11:02:29

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_buying.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "Currency", 
    "IBattlePassController", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IItemsCache", 
    "R", 
    "StyleBuyingPanelModel", 
    "StyleBuyingProcessor", 
    "StyleBuyingStatus", 
    "VehiclePreviewBottomPanelStyleBuying", 
    "VehiclePreviewBottomPanelStyleBuyingMeta", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_StyleBuyingPanelView", 
    "absolute_import", 
    "dependency", 
    "dyn_utils", 
    "g_currentPreviewVehicle", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.R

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getCurrency", 
    "getLevel", 
    "getPrice", 
    "getStatus", 
    "getUserCurrency", 
    "onBuy", 
    "setCurrency", 
    "setLevel", 
    "setPrice", 
    "setStatus", 
    "setUserCurrency"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getUserCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setUserCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_StyleBuyingProcessor__buy", 
    "_StyleBuyingProcessor__itemsCache", 
    "_StyleBuyingProcessor__obtainByDynamicCurrency", 
    "_StyleBuyingProcessor__obtainByOrdinaryCurrency", 
    "buy", 
    "mayObtain", 
    "setBuyParams", 
    "setConfiramtionKey", 
    "setStyle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor._StyleBuyingProcessor__buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByDynamicCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByOrdinaryCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.mayObtain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.setBuyParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.setConfiramtionKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmationKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.setStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AVAILABLE", 
    "BPNOTPASSED", 
    "NOTENOUGHMONEY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingStatus"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_makeInjectView", 
    "setBuyParams", 
    "setStyleInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelStyleBuyingMeta.VehiclePreviewBottomPanelStyleBuyingMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying.setBuyParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying.setStyleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style, price, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuyingMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewFlags"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_StyleBuyingPanelView__applyStyle", 
    "_StyleBuyingPanelView__battlePass", 
    "_StyleBuyingPanelView__buyingProcessor", 
    "_StyleBuyingPanelView__customizationService", 
    "_StyleBuyingPanelView__dynPrice", 
    "_StyleBuyingPanelView__hangarSpace", 
    "_StyleBuyingPanelView__itemsCache", 
    "_StyleBuyingPanelView__level", 
    "_StyleBuyingPanelView__onBuy", 
    "_StyleBuyingPanelView__onVehicleChangeStarted", 
    "_StyleBuyingPanelView__onVehicleChanged", 
    "_StyleBuyingPanelView__onVehicleLoadFinished", 
    "_StyleBuyingPanelView__onVehicleLoadStarted", 
    "_StyleBuyingPanelView__ordPrice", 
    "_StyleBuyingPanelView__prepareVMData", 
    "_StyleBuyingPanelView__updateVMData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoaded", 
    "setBuyParams", 
    "setStyleInfo", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__applyStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleLoadFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__prepareVMData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__updateVMData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView.setBuyParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView.setStyleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style, price, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewFlags - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByOrdinaryCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.setBuyParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByDynamicCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor._StyleBuyingProcessor__buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.setStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.mayObtain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.setConfiramtionKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuyingMeta - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._getCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleLoadFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__applyStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._onLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__prepareVMData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleLoadStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__updateVMData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView.setStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView.setBuyParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingStatus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingStatus._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getUserCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setUserCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelStyleBuyingMeta.VehiclePreviewBottomPanelStyleBuyingMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying.setBuyParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying.setStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.layoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.flags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.proxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.model (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createPopOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)