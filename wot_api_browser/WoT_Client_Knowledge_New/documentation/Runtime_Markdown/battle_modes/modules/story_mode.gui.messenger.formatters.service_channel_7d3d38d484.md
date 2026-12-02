# story_mode.gui.messenger.formatters.service_channel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.messenger.formatters.service_channel
- **Objects:** 294
- **Updated:** 2026-12-02 11:22:59

## Objects

### story_mode.gui.messenger.formatters.service_channel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/messenger/formatters/service_channel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BattleResultsFormatter", 
    "IBattlePassController", 
    "IBattleResultsService", 
    "ICustomizationService", 
    "IItemsCache", 
    "IStoryModeController", 
    "MessageData", 
    "MissionId", 
    "R", 
    "SCENARIO_RESULT", 
    "ServiceChannelFormatter", 
    "StoryModeAwardFormatter", 
    "StoryModeResultsFormatter", 
    "TimeFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getItemTypeID", 
    "getRewardList", 
    "getTasksCount", 
    "getUserName", 
    "time_utils", 
    "vehicles_core", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_BattleResultsFormatter__BRResultKeys", 
    "_BattleResultsFormatter__FLResultsKeys", 
    "_BattleResultsFormatter__MTResultKeys", 
    "_BattleResultsFormatter__StPatrickKeys", 
    "_BattleResultsFormatter__battleRoyaleController", 
    "_BattleResultsFormatter__battleRoyaleProgressionCtrl", 
    "_BattleResultsFormatter__eventsCache", 
    "_BattleResultsFormatter__getBrProgressionTokenQuestBonus", 
    "_BattleResultsFormatter__getCoinsQuestBonus", 
    "_BattleResultsFormatter__getRestBonusXPFactor", 
    "_BattleResultsFormatter__goldTemplateKey", 
    "_BattleResultsFormatter__lobbyContext", 
    "_BattleResultsFormatter__makeAchievementsAndBadgesStrings", 
    "_BattleResultsFormatter__makeBRCoinString", 
    "_BattleResultsFormatter__makeBRProgressionTokenString", 
    "_BattleResultsFormatter__makeBattlePassProgressionString", 
    "_BattleResultsFormatter__makeCommendationsString", 
    "_BattleResultsFormatter__makeCreditsExString", 
    "_BattleResultsFormatter__makeCurrencyString", 
    "_BattleResultsFormatter__makeFLModifierString", 
    "_BattleResultsFormatter__makeGoldString", 
    "_BattleResultsFormatter__makeMapsTrainingMsgCtx", 
    "_BattleResultsFormatter__makeMapsTrainingRewardsMsg", 
    "_BattleResultsFormatter__makePiggyBankString", 
    "_BattleResultsFormatter__makeQuestsAchieve", 
    "_BattleResultsFormatter__makeRankedBonusString", 
    "_BattleResultsFormatter__makeRankedFlowStrings", 
    "_BattleResultsFormatter__makeSTPCoinString", 
    "_BattleResultsFormatter__makeVehicleLockString", 
    "_BattleResultsFormatter__makeXpExString", 
    "_BattleResultsFormatter__questsTemplateKey", 
    "_BattleResultsFormatter__rankedController", 
    "_BattleResultsFormatter__restBonusCtrl", 
    "_battleResultKeys", 
    "_formatMessages", 
    "_getAdditionalBonusValue", 
    "_getBattleResultsKey", 
    "_getBattleTypeDescr", 
    "_getFairplayData", 
    "_prepareFormatData", 
    "format", 
    "isNotify"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuestIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, credit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, credits_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleNames, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, arenaType, arenaCreateTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detailedRewards, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController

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

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Equipment and Consumables, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Vehicles

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.MissionId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "FIVE", 
    "FOUR", 
    "ONE", 
    "SEVEN", 
    "SIX", 
    "THREE", 
    "TWO", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.MissionId._member_type_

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
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.MissionId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### story_mode.gui.messenger.formatters.service_channel.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.messenger.formatters.service_channel.SCENARIO_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LOSE", 
    "PARTIAL", 
    "WIN"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.StoryModeAwardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_StoryModeAwardFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.StoryModeAwardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.StoryModeAwardFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_battlePass", 
    "_battleResultsService", 
    "_customizationService", 
    "_itemsCache", 
    "_prepareFormatData", 
    "_storyModeCtrl", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter._prepareFormatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.getItemTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.getRewardList

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.getTasksCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progressInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.getUserName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### story_mode.gui.messenger.formatters.service_channel.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

## Relationships

- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isDisabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasExtra (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterIDs (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.activateChapter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getStylesConfig (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getRewardLogic (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterState (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.takeAllRewards (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonNum (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterIndex (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isPaused (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFreePoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isRareLevel (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getState (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChapterExists (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelProgression (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelPoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isFinalLevel (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterConfig (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSingleAward (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isValidBattleType (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isHoliday (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isExtraChapter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isActive (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isBought (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChapterActive (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isVisible (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getRewardTypes (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.buyItems (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setDOFenabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.fini (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.createCtx (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.destroyCtx (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCamouflages (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.resetHighlighting (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.closeCustomization (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getStyles (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.init (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.showCustomization (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getPaints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.selectRegions (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItems (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.stopHighlighter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isOver3dScene (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getHightlighter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getAnchorParams (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.startHighlighter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getSelectionMode (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setDOFparams (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItemByID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isRegionSelected (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCtx (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.highlightRegions (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItemByCD (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ICustomizationService.sellItem (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getResultsVO (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.fini (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.requestResults (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.requestEmblem (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.clear (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.postResult (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.init (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.IItemsCache.waitForSync (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.IItemsCache.items (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IItemsCache.update (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IItemsCache.fini (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IItemsCache.init (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IItemsCache.onDisconnected (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter.format (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter._prepareFormatData (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.MissionId - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.MissionId - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.MissionId._member_type_ (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter.format (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter.isNotify (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.StoryModeAwardFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.StoryModeAwardFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.StoryModeAwardFormatter.format (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.messenger.formatters.service_channel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.messenger.formatters.service_channel - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- story_mode.gui.messenger.formatters.service_channel.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> story_mode.gui.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> story_mode.gui.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)