# web.client_web_api.battle_pass

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.client_web_api.battle_pass
- **Objects:** 123
- **Updated:** 2026-12-02 11:23:39

## Objects

### web.client_web_api.battle_pass

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/client_web_api/battle_pass/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BattlePassEventHandler", 
    "C2WHandler", 
    "EventsHandler", 
    "IBattlePassController", 
    "absolute_import", 
    "c2w", 
    "dependency", 
    "formatBattlePassInfo"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.BattlePassEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattlePassEventHandler__battlePass", 
    "_BattlePassEventHandler__sendInfo", 
    "_getEvents", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.BattlePassEventHandler._BattlePassEventHandler__sendInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.BattlePassEventHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.BattlePassEventHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.BattlePassEventHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.BattlePassEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.BattlePassEventHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.BattlePassEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.BattlePassEventHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.C2WHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### web.client_web_api.battle_pass.C2WHandler._C2WHandler__cachePrevious

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### web.client_web_api.battle_pass.C2WHandler._C2WHandler__hashedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.C2WHandler._C2WHandler__isDuplicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### web.client_web_api.battle_pass.C2WHandler._sendWebEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.C2WHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### web.client_web_api.battle_pass.C2WHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### web.client_web_api.battle_pass.C2WHandler.preventIdentical

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler"
}

**Additional Topics:** Events and Handlers

### web.client_web_api.battle_pass.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler"
}

**Additional Topics:** Events and Handlers

### web.client_web_api.battle_pass.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler"
}

**Additional Topics:** Events and Handlers

### web.client_web_api.battle_pass.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler"
}

**Additional Topics:** Events and Handlers

### web.client_web_api.battle_pass.IBattlePassController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### web.client_web_api.battle_pass.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### web.client_web_api.battle_pass.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### web.client_web_api.battle_pass.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.client_web_api.battle_pass.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.client_web_api.battle_pass.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### web.client_web_api.battle_pass.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.client_web_api.battle_pass.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.client_web_api.battle_pass.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.client_web_api.battle_pass.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.client_web_api.battle_pass.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.client_web_api.battle_pass.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### web.client_web_api.battle_pass.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### web.client_web_api.battle_pass.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.client_web_api.battle_pass.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.client_web_api.battle_pass.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.client_web_api.battle_pass.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.client_web_api.battle_pass.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.client_web_api.battle_pass.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### web.client_web_api.battle_pass.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.battle_pass.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.client_web_api.battle_pass.c2w

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### web.client_web_api.battle_pass.formatBattlePassInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- web.client_web_api.battle_pass.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.battle_pass.EventsHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.EventsHandler._getRestrictions (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.EventsHandler._getListeners (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.EventsHandler._getCallbacks (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.EventsHandler._unsubscribe (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.EventsHandler._subscribe (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.EventsHandler._getEvents (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isDisabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.hasExtra (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getSeasonID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getChapterIDs (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isEnabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.activateChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getStylesConfig (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getRewardLogic (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getChapterState (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.takeAllRewards (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getSeasonNum (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getChapterIndex (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isPaused (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getFreePoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isRareLevel (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getState (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isChapterExists (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getLevelProgression (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getLevelPoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isFinalLevel (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getChapterConfig (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getSingleAward (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isCompleted (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isValidBattleType (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isHoliday (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isExtraChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isActive (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isBought (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isChapterActive (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.isVisible (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController - **DECLARES_METHOD** -> web.client_web_api.battle_pass.IBattlePassController.getRewardTypes (Runtime class dictionary)
- web.client_web_api.battle_pass.BattlePassEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.battle_pass.BattlePassEventHandler - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- web.client_web_api.battle_pass.BattlePassEventHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.BattlePassEventHandler.fini (Runtime class dictionary)
- web.client_web_api.battle_pass.BattlePassEventHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.BattlePassEventHandler._getEvents (Runtime class dictionary)
- web.client_web_api.battle_pass.BattlePassEventHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.BattlePassEventHandler._BattlePassEventHandler__sendInfo (Runtime class dictionary)
- web.client_web_api.battle_pass.BattlePassEventHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.BattlePassEventHandler.init (Runtime class dictionary)
- web.client_web_api.battle_pass - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.client_web_api.battle_pass.C2WHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.battle_pass.C2WHandler - **DECLARES_PROPERTY** -> web.client_web_api.battle_pass.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.battle_pass.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.battle_pass.C2WHandler._sendWebEvent (Runtime class dictionary)