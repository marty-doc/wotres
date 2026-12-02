# gui.Scaleform.daapi.view.lobby.server_events.events_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.server_events.events_helpers
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:52

## Objects

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ALLIANCE_TO_NATIONS", 
    "BATTLE_MATTERS_QUEST_ID", 
    "BATTLE_PASS_RANDOM_QUEST_ID_PREFIX", 
    "BattlePassConsts", 
    "BattlePassProgress", 
    "BattleTokensBonus", 
    "EVENT_TYPE", 
    "EventInfoModel", 
    "EventPostBattleInfo", 
    "FINISH_TIME_LEFT_TO_SHOW", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS", 
    "IBattlePassController", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "MAX_BONUS_LIMIT", 
    "MISSIONS_STATES", 
    "MotiveQuestPostBattleInfo", 
    "NON_CHAPTER_ID", 
    "OldStyleBonusesFormatter", 
    "PERSONAL_MISSIONS", 
    "PERSONAL_MISSIONS_ALIASES", 
    "PM_BRANCH", 
    "PersonalMissionPostBattleInfo", 
    "PostBattleConditionsFormatter", 
    "Progression2dStyleFormater", 
    "QUESTS", 
    "QUESTS_ALIASES", 
    "QuestInfoModel", 
    "QuestPostBattleInfo", 
    "R", 
    "START_TIME_LIMIT", 
    "TOOLTIPS", 
    "TYPE_CHECKING", 
    "_AWARDS_PER_PAGE", 
    "_BattleMattersQuestInfo", 
    "_BattlePassRandomQuestPostBattleInfo", 
    "_ChapterProgress", 
    "_getEventInfoData", 
    "_ms", 
    "_questBranchToTabMap", 
    "absolute_import", 
    "backport", 
    "conditions", 
    "constants", 
    "convertTokensInBonusData", 
    "defaultdict", 
    "dependency", 
    "division", 
    "first", 
    "formatters", 
    "get2dProgressionStylePostBattleInfo", 
    "getBonusDataFromOneOfBonuses", 
    "getC11n2dProgressionLinkBtnParams", 
    "getChainVehRequirements", 
    "getChainVehTypeAndLevelRestrictions", 
    "getDataByC11nQuest", 
    "getEventPostBattleInfo", 
    "getNationText", 
    "getNationsFilterAssetPath", 
    "getNationsForChain", 
    "getPostProgressionLevel", 
    "i18n", 
    "icons", 
    "int2roman", 
    "isDailyQuest", 
    "isPostProgressionChapter", 
    "makeHtmlString", 
    "namedtuple", 
    "operator", 
    "quest_settings", 
    "round_py2_style_int", 
    "text_styles", 
    "time_utils", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BATTLE_MATTERS_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_matters

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BATTLE_PASS_RANDOM_QUEST_ID_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_pass_random

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassConsts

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getUserName", 
    "eventsCache", 
    "formatValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.getWrappedEpicBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getDailyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getTillTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getWeeklyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel.getDailyProgressResetTimeDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_filterBonuses", 
    "_getBonusCount", 
    "_getBonuses", 
    "_getEventsByIDs", 
    "_getProgressValues", 
    "_getProgresses", 
    "getInfo", 
    "getPostBattleInfo"
  ], 
  "bases": [
    "gui.server_events.events_helpers.EventInfoModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._filterBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getBonusCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getEventsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ids, svrEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getProgressValues

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getProgresses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pCur, pPrev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo.getInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo.getPostBattleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, svrEvents, pCur, pPrev, isProgressReset, isCompleted, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MAX_BONUS_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MotiveQuestPostBattleInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getPostBattleInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MotiveQuestPostBattleInfo.getPostBattleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, svrEvents, pCur, pPrev, isProgressReset, isCompleted, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MotiveQuestPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.NON_CHAPTER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "AWARDS_1_LINKAGE", 
    "AWARDS_2_LINKAGE", 
    "AWARDS_3_LINKAGE", 
    "AWARDS_4_LINKAGE", 
    "AWARDS_CMP_LINKAGES", 
    "BADGES_1_LINKAGE", 
    "BADGES_2_LINKAGE", 
    "BADGES_3_LINKAGE", 
    "BADGES_4_LINKAGE", 
    "BADGES_5_LINKAGE", 
    "BADGES_CMP_LINKAGES", 
    "CHAIN_BTN_LINKACGE", 
    "FREE_SHEET_PM2_POPOVER", 
    "FREE_SHEET_POPOVER", 
    "OPERATION_COMPLETE_FULL_STATE", 
    "OPERATION_COMPLETE_STATE", 
    "OPERATION_CURRENT_STATE", 
    "OPERATION_DISABLED_STATE", 
    "OPERATION_LOCKED_STATE", 
    "OPERATION_MAIN_AWARD_LINKAGE", 
    "OPERATION_NO_VEHICLE_STATE", 
    "OPERATION_PAUSED_STATE", 
    "OPERATION_POSTPONED_STATE", 
    "OPERATION_STATES", 
    "OPERATION_UNLOCKED_STATE", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_1_ID", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_2_ID", 
    "PERONAL_MISSIONS_PM_TYPE_PERSONAL_MISSION_2", 
    "PERONAL_MISSIONS_PM_TYPE_REGULAR", 
    "PERSONAL_MISSIONS2_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_LINKAGE", 
    "PERSONAL_MISSIONS_MAP_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_OPERATIONS", 
    "PERSONAL_MISSIONS_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_OPERATION_AWARDS_SCREEN_ALIAS", 
    "PERSONAL_MISSIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_PLAN_AT_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_HT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_LT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_MT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_1_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_2_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_QUEST_AWARD_SCREEN_ALIAS", 
    "PERSONAL_MISSION_BROWSER_VIEW_ALIAS", 
    "PERSONAL_MISSION_FIRST_ENTRY_AWARD_VIEW_ALIAS", 
    "PM_S1_PLAN_1_URL", 
    "PM_S1_PLAN_2_URL", 
    "PM_S1_PLAN_3_URL", 
    "PM_S1_PLAN_4_URL", 
    "PM_S1_PLAN_5_URL", 
    "PM_S2_PLAN_1_LINKAGE", 
    "PM_S2_PLAN_1_URL", 
    "PM_S2_PLAN_2_LINKAGE", 
    "PM_S2_PLAN_2_URL", 
    "PM_S2_PLAN_3_LINKAGE", 
    "PM_S2_PLAN_3_URL", 
    "PM_S2_PLAN_4_LINKAGE", 
    "PM_S2_PLAN_4_URL", 
    "POST_BATTLE_STATE_DONE", 
    "POST_BATTLE_STATE_FAILED", 
    "POST_BATTLE_STATE_FULL_DONE", 
    "POST_BATTLE_STATE_IN_PROGRESS", 
    "POST_BATTLE_STATE_NONE", 
    "REGION_COMPLETED", 
    "REGION_DISABLED", 
    "REGION_FULLY_COMPLETED", 
    "REGION_IN_PROGRESS", 
    "REGION_NOT_AVAILABLE", 
    "REGION_NOT_COMPLETED", 
    "REGION_ON_PAUSE", 
    "REGION_STATES", 
    "TANK_GIRLS_POPOVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PM_BRANCH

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PostBattleConditionsFormatter__event", 
    "_PostBattleConditionsFormatter__getPureConditionStatusValues", 
    "_PostBattleConditionsFormatter__getPureConditionsData", 
    "_PostBattleConditionsFormatter__getTitleStatusValues", 
    "_PostBattleConditionsFormatter__packBlock", 
    "_PostBattleConditionsFormatter__packCondition", 
    "_PostBattleConditionsFormatter__packStatusText", 
    "_PostBattleConditionsFormatter__packTitle", 
    "_PostBattleConditionsFormatter__storage", 
    "_PostBattleConditionsFormatter__wasFailed", 
    "_PostBattleConditionsFormatter__wasMultiplied", 
    "getConditionsData", 
    "getFailedDescription", 
    "getMultiplierDescription"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getPureConditionStatusValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getPureConditionsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getTitleStatusValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packBlock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packCondition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packStatusText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statusConditionValues)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packTitle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter.getConditionsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter.getFailedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter.getMultiplierDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "c11nService", 
    "getProgress", 
    "getProgressRate", 
    "getStatus", 
    "getTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event, pCur, pPrev, isCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getProgressRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event, pCur, pPrev, isCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getActiveDateTimeString", 
    "_getCompleteDailyStatus", 
    "_getCompleteKey", 
    "_getCompleteWeeklyKey", 
    "_getCompleteWeeklyStatus", 
    "_getDailyResetStatus", 
    "_getWeeklyResetStatus", 
    "getTimerMsg"
  ], 
  "bases": [
    "gui.server_events.events_helpers.EventInfoModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteDailyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completeKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteWeeklyKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteWeeklyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completeKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getDailyResetStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetLabelKey, labeFormatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getWeeklyResetStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetLabelKey, labeFormatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "PROGRESS_TOOLTIP_MAX_ITEMS", 
    "_getBonusCount", 
    "_getBonuses", 
    "_getProgressValues", 
    "_getStatus", 
    "itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo", 
    "gui.server_events.events_helpers.QuestInfoModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getBonusCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getProgressValues

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getProgresses", 
    "getInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo._getProgresses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pCur, pPrev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo.getInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ChapterProgress(previousPoints, currentPoints, previousLevel, currentLevel, currentLevelPoints, maxLevelPoints)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentLevel", 
    "currentLevelPoints", 
    "currentPoints", 
    "maxLevelPoints", 
    "previousLevel", 
    "previousPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ChapterProgress object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ChapterProgress object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.currentLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.currentLevelPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.currentPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.maxLevelPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.previousLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.previousPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._getEventInfoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.convertTokensInBonusData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, bonusData, questTokensConvertion, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.defaultdict"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.get2dProgressionStylePostBattleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getBonusDataFromOneOfBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getC11n2dProgressionLinkBtnParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getChainVehTypeAndLevelRestrictions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation, chainID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getDataByC11nQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getNationText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getNationsFilterAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getPostProgressionLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.getWrappedEpicBonusList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.formatValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.isShowInGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus._getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo - **INHERITS** -> gui.server_events.events_helpers.QuestInfoModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getProgressValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getBonusCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MotiveQuestPostBattleInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MotiveQuestPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MotiveQuestPostBattleInfo.getPostBattleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getPureConditionsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter.getFailedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter.getMultiplierDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter.getConditionsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getPureConditionStatusValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packStatusText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getTitleStatusValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel - **INHERITS** -> gui.server_events.events_helpers.EventInfoModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteDailyStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel.getTimerMsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getWeeklyResetStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteWeeklyKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getDailyResetStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteWeeklyStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.currentLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.currentPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.currentLevelPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.previousLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.previousPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.maxLevelPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers - **IMPORTS** -> gui.server_events.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo._getProgresses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getProgressRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers - **IMPORTS** -> gui.server_events.conditions (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo - **INHERITS** -> gui.server_events.events_helpers.EventInfoModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo.getPostBattleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getEventsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getProgresses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getBonusCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getProgressValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._filterBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.OldStyleBonusesFormatter - **INHERITS** -> gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.OldStyleBonusesFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.OldStyleBonusesFormatter.getFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MISSIONS_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo.getPostBattleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo._getStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getActionDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattlePassRandomQuestPostBattleInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattlePassRandomQuestPostBattleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattlePassRandomQuestPostBattleInfo._filterBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.bpTopPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.battlePassComplete (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getCurrentLevelPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.hasBattlePass (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress._BattlePassProgress__initExtendedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.bonusCapPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.questPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getLevelAwardsByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getPreviousLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getPointsDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.pointsAux (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.isLevelReached (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress._BattlePassProgress__getRewardType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.bpTopExternalPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.bpTopExternalPointsTotalAmount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress._BattlePassProgress__isQuestCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.hasProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.isLevelMax (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.previousChapterID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.isApplied (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.currentChapterID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getMaxLevelPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getLevelAwards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.isDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.availablePoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)