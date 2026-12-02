# gui.battle_pass.battle_pass_package

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_pass.battle_pass_package
- **Objects:** 261
- **Updated:** 2026-12-02 11:04:24

## Objects

### gui.battle_pass.battle_pass_package

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/battle_pass_package.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BattlePassAwardsManager", 
    "BattlePassConsts", 
    "BattlePassPackage", 
    "IBattlePassController", 
    "IEventsCache", 
    "IItemsCache", 
    "MIN_LEVEL", 
    "Money", 
    "PackageAnyLevels", 
    "absolute_import", 
    "dependency", 
    "generatePackage", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassAwardsManager__bonusesLayoutController", 
    "composeBonuses", 
    "getBigIcon", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "uniteTokenBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager.composeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassAwardsManager"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassAwardsManager"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager.hideInvisible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassAwardsManager"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassAwardsManager"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager.sortBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassAwardsManager"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager.uniteTokenBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassAwardsManager"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FAKE_QUEST_ID", 
    "FREE_MASK", 
    "MINIMAL_CHAPTER_NUMBER", 
    "PAID_MASK", 
    "RARE_REWARD_TAG", 
    "REWARD_BOTH", 
    "REWARD_FREE", 
    "REWARD_PAID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_BattlePassPackage__TOP_PRIORITY_REWARDS_COUNT", 
    "_BattlePassPackage__battlePass", 
    "_BattlePassPackage__buyWithRemainingLevels", 
    "_BattlePassPackage__chapterID", 
    "_BattlePassPackage__eventsCache", 
    "_BattlePassPackage__getPriceBP", 
    "_BattlePassPackage__getUnreachedLevelsPrice", 
    "_BattlePassPackage__itemsCache", 
    "_BattlePassPackage__seasonID", 
    "_getMaxLevel", 
    "changeWithLevels", 
    "getChapterID", 
    "getChapterState", 
    "getCurrentLevel", 
    "getDynamicLevelsCount", 
    "getExpireTime", 
    "getFutureAwards", 
    "getLevelsCount", 
    "getLevelsRange", 
    "getNowAwards", 
    "getPrice", 
    "getRemainingLevelsCount", 
    "getSeasonID", 
    "getTopPriorityAwards", 
    "hasBattlePass", 
    "isBought", 
    "isExtra", 
    "isHoliday", 
    "isLocked", 
    "isVisible", 
    "isWithLevels", 
    "resetWithLevels", 
    "setLevels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage._BattlePassPackage__getPriceBP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlePassCost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage._BattlePassPackage__getUnreachedLevelsPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage._getMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.changeWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getDynamicLevelsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getFutureAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getLevelsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getLevelsRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getNowAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getRemainingLevelsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.getTopPriorityAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.hasBattlePass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.isBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.isExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.isWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.resetWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.BattlePassPackage.setLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.IBattlePassController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_pass.battle_pass_package.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_pass.battle_pass_package.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_pass.battle_pass_package.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_pass.battle_pass_package.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_pass.battle_pass_package.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_pass.battle_pass_package.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_pass.battle_pass_package.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_pass.battle_pass_package.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.battle_pass.battle_pass_package.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.battle_pass.battle_pass_package.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.battle_pass.battle_pass_package.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.battle_pass.battle_pass_package.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.battle_pass.battle_pass_package.IItemsCache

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

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.MIN_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_package.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.battle_pass.battle_pass_package.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_package.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Progression and Economy

### gui.battle_pass.battle_pass_package.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_PackageAnyLevels__battlePass", 
    "_PackageAnyLevels__dynamicLevelsCount", 
    "_PackageAnyLevels__itemsCache", 
    "changeWithLevels", 
    "getDynamicLevelsCount", 
    "getFutureAwards", 
    "getLevelsCount", 
    "getLevelsRange", 
    "getNowAwards", 
    "getPrice", 
    "hasBattlePass", 
    "isBought", 
    "isLocked", 
    "isVisible", 
    "isWithLevels", 
    "resetWithLevels", 
    "setLevels"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_package.BattlePassPackage"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.changeWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.getDynamicLevelsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.getFutureAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.getLevelsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.getLevelsRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.getNowAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.hasBattlePass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.isBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.isWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.resetWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.PackageAnyLevels.setLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.generatePackage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_package.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, File System and Packages, Resources and Configuration

## Relationships

- gui.battle_pass.battle_pass_package.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **INHERITS** -> gui.battle_pass.battle_pass_package.BattlePassPackage (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.hasBattlePass (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.getNowAwards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.changeWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.getPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.getFutureAwards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.getDynamicLevelsCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.getLevelsRange (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.getLevelsCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.isBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.isLocked (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.isVisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.isWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.resetWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.PackageAnyLevels.setLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.Money.gold (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.getShortage (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.replace (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money._setValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.apply (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.Money.eventCoin (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.Money.equipCoin (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.iterallitems (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.getNegative (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.toMoneyTuple (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.hasMoney (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.get (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.Money.bpcoin (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.replaceAll (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.iteritems (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.copy (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.Money.crystal (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.getPositive (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.toAbs (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.getCurrency (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.isDefined (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.makeMoney (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.isCompound (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.extractMoneyDict (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money._Money__convert (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.isSet (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.Money.currencies (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.exchange (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.makeFrom (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.isCurrencyDefined (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money._copy (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.toNonNegative (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.toDictsList (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.toSignDict (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.getSetCurrencies (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.Money.credits (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.items (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.toDict (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.Money.getSignValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_package - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getTopPriorityAwards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getRemainingLevelsCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.changeWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getSeasonID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getExpireTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage._getMaxLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.isLocked (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.setLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getNowAwards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.hasBattlePass (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.isHoliday (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getChapterState (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage._BattlePassPackage__getPriceBP (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getFutureAwards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getDynamicLevelsCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getLevelsRange (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getLevelsCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.isBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.isExtra (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage._BattlePassPackage__getUnreachedLevelsPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.isVisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.getChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.isWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassPackage.resetWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.IItemsCache.items (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IItemsCache.update (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IItemsCache.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IItemsCache.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_pass.battle_pass_package - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_pass.battle_pass_package.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getGroups (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.IEventsCache.prefetcher (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.IEventsCache.questsProgress (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getCompensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.IEventsCache.isStarted (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.start (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_pass.battle_pass_package.IEventsCache.waitForSync (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.stop (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.clear (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getRentAction (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getEvents (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getActions (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.update (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getItemAction (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassAwardsManager.uniteTokenBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassAwardsManager.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassAwardsManager.getBigIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassAwardsManager.sortBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassAwardsManager.hideInvisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_package.BattlePassAwardsManager.composeBonuses (Runtime class dictionary)