# gui.impl.lobby.battle_pass.battle_pass_wot_plus

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_pass.battle_pass_wot_plus
- **Objects:** 158
- **Updated:** 2026-12-02 11:10:39

## Objects

### gui.impl.lobby.battle_pass.battle_pass_wot_plus

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_pass/battle_pass_wot_plus.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IBattlePassController", 
    "ISteamCompletionController", 
    "IWotPlusController", 
    "WotPlusTier", 
    "_MAX_INT", 
    "absolute_import", 
    "extractMinValueFromRange", 
    "getCurrentModelTierSettings", 
    "getMergedWotPlusPointsList", 
    "getWotPlusBattlePassTier", 
    "getWotPlusPerBattlePoints", 
    "isValidWotPlusTier", 
    "isWotPlusBattlePassAvailableForAnyTier", 
    "replace_none_kwargs", 
    "sys", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController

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

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isAddEmailOverlayShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isLockNotificationManagerNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isSteamAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.setAddEmailOverlayShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.WotPlusTier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.extractMinValueFromRange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fromIndex, toIndex, targetList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.getCurrentModelTierSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tierID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.getMergedWotPlusPointsList

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.getWotPlusBattlePassTier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.getWotPlusPerBattlePoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.isValidWotPlusTier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tierID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.isWotPlusBattlePassAvailableForAnyTier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.WotPlusTier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus - **IMPORTS** -> typing (Runtime module namespace reference)