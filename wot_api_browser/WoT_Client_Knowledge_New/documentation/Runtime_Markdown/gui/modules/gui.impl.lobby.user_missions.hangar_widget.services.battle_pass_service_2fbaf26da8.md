# gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service
- **Objects:** 121
- **Updated:** 2026-12-02 11:13:48

## Objects

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/battle_pass_service.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BattlePassService", 
    "Event", 
    "IBattlePassController", 
    "IBattlePassService", 
    "ServiceEvents", 
    "absolute_import", 
    "dependency", 
    "g_prbLoader"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassService__battlePassController", 
    "_isValidBattleTypeForBattlePass", 
    "_onBattlePassEvent", 
    "finalize", 
    "isVisible", 
    "onPrbEntitySwitched", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService", 
    "gui.impl.lobby.user_missions.hangar_widget.services.service_events.ServiceEvents"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService._isValidBattleTypeForBattlePass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService._onBattlePassEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "finalize", 
    "isVisible", 
    "onBattlePassChanged", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ServiceEvents__onAccountBecomeNonPlayer", 
    "_ServiceEvents__onLobbyInited", 
    "startListening", 
    "startServiceEvents", 
    "stopListening", 
    "stopServiceEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents._ServiceEvents__onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents._ServiceEvents__onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.startServiceEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.stopServiceEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Hangar and Garage

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.services.service_events.ServiceEvents (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService._isValidBattleTypeForBattlePass (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService._onBattlePassEvent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents._ServiceEvents__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.stopServiceEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.startServiceEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents._ServiceEvents__onLobbyInited (Runtime class dictionary)