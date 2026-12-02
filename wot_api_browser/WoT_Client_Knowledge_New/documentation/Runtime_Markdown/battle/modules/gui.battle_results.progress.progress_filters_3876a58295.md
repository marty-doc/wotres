# gui.battle_results.progress.progress_filters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.progress.progress_filters
- **Objects:** 211
- **Updated:** 2026-12-02 11:04:38

## Objects

### gui.battle_results.progress.progress_filters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/progress/progress_filters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "IBattlePassController", 
    "IChallengesController", 
    "IEventsCache", 
    "PM_BRANCH", 
    "VehicleProgressHelper", 
    "battleMattersProgressFilter", 
    "battlePassProgressFilter", 
    "challengesMissionsProgressFilter", 
    "commonBattleQuestsProgressFilter", 
    "constants", 
    "copy", 
    "dailyQuestsProgressFilter", 
    "dependency", 
    "getBranchByOperationId", 
    "getPrestigeProgress", 
    "isBattleMattersQuestID", 
    "isChallengeQuest", 
    "isCommonBattleQuest", 
    "isDailyQuest", 
    "isPMOperationAndMissionEnabled", 
    "isPremium", 
    "isQuestCompleted", 
    "isWeeklyQuest", 
    "isWithoutAwardListBranchQuest", 
    "itervalues", 
    "packQuestProgressData", 
    "parseChallengeQuestId", 
    "personalMissionProgressFilter", 
    "personal_missions", 
    "prestigeProgressFilter", 
    "typing", 
    "vehicleProgressFilter", 
    "viewitems", 
    "weeklyQuestsProgressFilter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController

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

### gui.battle_results.progress.progress_filters.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.progress.progress_filters.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.progress.progress_filters.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_filters.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.progress.progress_filters.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.progress.progress_filters.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.progress.progress_filters.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.progress.progress_filters.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.progress.progress_filters.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.progress.progress_filters.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.progress.progress_filters.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.IChallengesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.activateChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.activeChallengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.availableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.challengesAvailableForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.getChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.getChallengeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.getNearestChallengeFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.getSoonEndingChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.getSoonEndingChallengesForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.getSortedChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.getTimeToNearestChallengeEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.getTimeToUpdateAvailableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.isChallengeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.isEnoughMoneyForRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.iterChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.restartChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID, isFree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.IChallengesController.surrenderChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.battle_results.progress.progress_filters.IChallengesController.systemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_filters.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_results.progress.progress_filters.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.battle_results.progress.progress_filters.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_filters.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_filters.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.VehicleProgressHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleProgressHelper__avgVehicleXp", 
    "_VehicleProgressHelper__getAvgBattles2NewSkill", 
    "_VehicleProgressHelper__getAvgBattles2Unlock", 
    "_VehicleProgressHelper__getBonusSkillsAmount", 
    "_VehicleProgressHelper__unlocks", 
    "_VehicleProgressHelper__vehTypeCompDescr", 
    "_VehicleProgressHelper__vehicle", 
    "_VehicleProgressHelper__vehicleXp", 
    "_getAvgVehicleXp", 
    "_itemsCache", 
    "_lobbyContext", 
    "clear", 
    "getNewSkilledTankmen", 
    "getReady2UnlockItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2NewSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avgTmanXp, tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.VehicleProgressHelper"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.VehicleProgressHelper._VehicleProgressHelper__getBonusSkillsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanToCheck, skillsCountBefore, skillsCountAfter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.VehicleProgressHelper"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.VehicleProgressHelper._getAvgVehicleXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.VehicleProgressHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.VehicleProgressHelper.getNewSkilledTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmenXps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.VehicleProgressHelper"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.VehicleProgressHelper.getReady2UnlockItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleBattleXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_filters.VehicleProgressHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.battleMattersProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.battlePassProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.challengesMissionsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.commonBattleQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.dailyQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.getBranchByOperationId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.getPrestigeProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.isBattleMattersQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.isChallengeQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.isCommonBattleQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.isDailyQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.isPMOperationAndMissionEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.isPremium

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.progress.progress_filters.isQuestCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, pPrev, pCur)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.isWeeklyQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.isWithoutAwardListBranchQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.packQuestProgressData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID, allCommonQuests, qProgress, isCompleted)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.parseChallengeQuestId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_filters.personalMissionProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.prestigeProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_filters.vehicleProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_filters.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_results.progress.progress_filters.weeklyQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.battle_results.progress.progress_filters.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.battle_results.progress.progress_filters.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_filters.IChallengesController.systemConfig (Runtime property descriptor)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_filters.IChallengesController.isEnabled (Runtime property descriptor)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_filters.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IChallengesController - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IChallengesController.getChallenge (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.VehicleProgressHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.progress.progress_filters.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.VehicleProgressHelper.getNewSkilledTankmen (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2Unlock (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.VehicleProgressHelper._getAvgVehicleXp (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.VehicleProgressHelper.clear (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.VehicleProgressHelper.getReady2UnlockItems (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2NewSkill (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.VehicleProgressHelper._VehicleProgressHelper__getBonusSkillsAmount (Runtime class dictionary)
- gui.battle_results.progress.progress_filters - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.battle_results.progress.progress_filters - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.battle_results.progress.progress_filters.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_filters.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getGroups (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_filters.IEventsCache.prefetcher (Runtime property descriptor)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.fini (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_filters.IEventsCache.questsProgress (Runtime property descriptor)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getCompensation (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_filters.IEventsCache.isStarted (Runtime property descriptor)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.start (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_filters.IEventsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.stop (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.init (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.clear (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getRentAction (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getEvents (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getActions (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.update (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getItemAction (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.battle_results.progress.progress_filters.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_filters.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.battle_results.progress.progress_filters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.progress.progress_filters - **IMPORTS** -> personal_missions (Runtime module namespace reference)
- gui.battle_results.progress.progress_filters - **IMPORTS** -> typing (Runtime module namespace reference)