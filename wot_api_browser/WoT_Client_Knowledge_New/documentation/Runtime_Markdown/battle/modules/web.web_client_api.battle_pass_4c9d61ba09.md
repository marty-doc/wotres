# web.web_client_api.battle_pass

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/web.web_client_api.battle_pass
- **Objects:** 135
- **Updated:** 2026-12-02 11:23:41

## Objects

### web.web_client_api.battle_pass

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/battle_pass/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BattlePassWebApi", 
    "BattlePassWebApiMixin", 
    "EVENT_BUS_SCOPE", 
    "Field", 
    "IBattlePassController", 
    "R", 
    "W2CSchema", 
    "WebCommandException", 
    "_R_VIEWS", 
    "_ShowViewSchema", 
    "_VIEWS_COMMANDS", 
    "_VIEWS_IDS", 
    "_isValidChapterID", 
    "_isValidTankman", 
    "_isValidViewID", 
    "_logger", 
    "absolute_import", 
    "basestring", 
    "chain", 
    "dependency", 
    "events", 
    "formatBattlePassInfo", 
    "g_eventBus", 
    "logging", 
    "showBattlePass", 
    "showBattlePassTankmenVoiceover", 
    "showShop", 
    "viewitems", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.BattlePassWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassWebApi__battlePass", 
    "_BattlePassWebApi__getTankmenScreenID", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "finishBattlePassPurchase", 
    "getHandlers", 
    "handleGetInfo", 
    "handleShowView", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### web.web_client_api.battle_pass.BattlePassWebApi.finishBattlePassPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### web.web_client_api.battle_pass.BattlePassWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.battle_pass.BattlePassWebApi.handleGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.BattlePassWebApi.handleShowView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.battle_pass.BattlePassWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "openBattlePassMainProgression", 
    "openBattlePassMainWithBuy", 
    "openBattlePassMainWithBuyLevels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.BattlePassWebApiMixin.openBattlePassMainProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.BattlePassWebApiMixin.openBattlePassMainWithBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.BattlePassWebApiMixin.openBattlePassMainWithBuyLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApiMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.battle_pass.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.Field"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.Field"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### web.web_client_api.battle_pass.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### web.web_client_api.battle_pass.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Localization and Text

### web.web_client_api.battle_pass.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.battle_pass.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.battle_pass.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### web.web_client_api.battle_pass.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.battle_pass.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.battle_pass.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.battle_pass.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.battle_pass.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.battle_pass.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### web.web_client_api.battle_pass.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### web.web_client_api.battle_pass.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.battle_pass.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.battle_pass.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.battle_pass.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.battle_pass.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.battle_pass.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.battle_pass.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.battle_pass.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.battle_pass.R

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

**Additional Topics:** XML and Game Configuration, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### web.web_client_api.battle_pass.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.WebCommandException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.battle_pass._R_VIEWS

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

**Additional Topics:** XML and Game Configuration, Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.battle_pass._ShowViewSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "chapter_id", 
    "id", 
    "tankman"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.battle_pass._isValidChapterID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass._isValidTankman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.battle_pass._isValidViewID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.battle_pass._logger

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.battle_pass.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### web.web_client_api.battle_pass.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.chain"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.battle_pass.chain"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.formatBattlePassInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.showBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.showBattlePassTankmenVoiceover

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.battle_pass.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### web.web_client_api.battle_pass.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.battle_pass.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.battle_pass.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- web.web_client_api.battle_pass.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isDisabled (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.hasExtra (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getSeasonID (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getChapterIDs (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isEnabled (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.activateChapter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getStylesConfig (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getRewardLogic (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getChapterState (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.takeAllRewards (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getSeasonNum (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getChapterIndex (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isPaused (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getFreePoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isRareLevel (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getState (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isChapterExists (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getLevelProgression (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getLevelPoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isFinalLevel (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getChapterConfig (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getSingleAward (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isCompleted (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isValidBattleType (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isHoliday (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isExtraChapter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isActive (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isBought (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isChapterActive (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.isVisible (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.web_client_api.battle_pass.IBattlePassController.getRewardTypes (Runtime class dictionary)
- web.web_client_api.battle_pass.WebCommandException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.battle_pass._ShowViewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.battle_pass.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.battle_pass.BattlePassWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.battle_pass.BattlePassWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_pass.BattlePassWebApi.finishBattlePassPurchase (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_pass.BattlePassWebApi.handleGetInfo (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_pass.BattlePassWebApi.handleShowView (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_pass.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApi - **DECLARES_METHOD** -> web.web_client_api.battle_pass.BattlePassWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_pass - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.battle_pass.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_pass.Field - **DECLARES_METHOD** -> web.web_client_api.battle_pass.Field.hasType (Runtime class dictionary)
- web.web_client_api.battle_pass.Field - **DECLARES_METHOD** -> web.web_client_api.battle_pass.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.battle_pass.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_pass - **IMPORTS** -> logging (Runtime module namespace reference)
- web.web_client_api.battle_pass.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_pass.chain - **DECLARES_METHOD** -> web.web_client_api.battle_pass.chain.from_iterable (Runtime class dictionary)
- web.web_client_api.battle_pass.chain - **DECLARES_METHOD** -> web.web_client_api.battle_pass.chain.next (Runtime class dictionary)
- web.web_client_api.battle_pass - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.battle_pass.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_pass.BattlePassWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_pass.BattlePassWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.battle_pass.BattlePassWebApiMixin.openBattlePassMainWithBuyLevels (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.battle_pass.BattlePassWebApiMixin.openBattlePassMainWithBuy (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.battle_pass.BattlePassWebApiMixin.openBattlePassMainProgression (Runtime class dictionary)
- web.web_client_api.battle_pass - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)