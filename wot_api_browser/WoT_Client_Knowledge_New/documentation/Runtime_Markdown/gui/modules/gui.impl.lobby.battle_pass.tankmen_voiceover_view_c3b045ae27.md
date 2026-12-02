# gui.impl.lobby.battle_pass.tankmen_voiceover_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_pass.tankmen_voiceover_view
- **Objects:** 225
- **Updated:** 2026-12-02 11:10:43

## Objects

### gui.impl.lobby.battle_pass.tankmen_voiceover_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_pass/tankmen_voiceover_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "Array", 
    "BattlePassSounds", 
    "BattlePassTankmenSource", 
    "CrewMemberSkillTooltip", 
    "IBattlePassController", 
    "R", 
    "SkillModel", 
    "TankmanModel", 
    "TankmanStates", 
    "TankmenVoiceoverPresenter", 
    "TankmenVoiceoverViewModel", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "getDataByTankman", 
    "getReceivedTankmenCount", 
    "getRecruitInfo", 
    "getShopURL", 
    "getTankmanFullName", 
    "logging", 
    "showShop", 
    "switchHangarOverlaySoundFilter", 
    "urljoin"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Security and Validation

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.removeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.BattlePassSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CONFIRM_BUY", 
    "HOLIDAY_REWARD_SCREEN", 
    "HOLIDAY_TASKS_ENTER", 
    "HOLIDAY_TASKS_EXIT", 
    "HOLIDAY_VOICEOVER_STOP", 
    "REGULAR_VOICEOVER_STOP", 
    "REWARD_SCREEN", 
    "SPECIAL_TASKS_ENTER", 
    "SPECIAL_TASKS_EXIT", 
    "TANK_POINTS_CAP", 
    "TASKS_ENTER", 
    "TASKS_EXIT", 
    "VIDEO_PAUSE", 
    "VIDEO_RESUME", 
    "VIDEO_STOP", 
    "VOICEOVER_STOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.BattlePassTankmenSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PROGRESSION", 
    "SHOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.CrewMemberSkillTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.CrewMemberSkillTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, isZero, hasZeroPerk)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.CrewMemberSkillTooltip"
}

**Additional Topics:** Crew and Skills, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.CrewMemberSkillTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.CrewMemberSkillTooltip"
}

**Additional Topics:** Crew and Skills, Sound and Audio, Battle Logic, Battle Modes and Scenarios

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController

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

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Vehicle Customization, Entities and Components

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Vehicles, Sound and Audio, Battle Logic, Entities and Components

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Vehicles, Sound and Audio, Battle Logic, Entities and Components

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Vehicles, Sound and Audio, Battle Logic, Entities and Components

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Vehicle Customization, Entities and Components

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Vehicles, Sound and Audio, Battle Logic, Entities and Components

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Vehicles, Sound and Audio, Battle Logic, Entities and Components

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Battle Logic, Entities and Components

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Vehicles, Sound and Audio, Battle Logic, Entities and Components

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Sound and Audio, Battle Logic, Entities and Components

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Vehicles, Sound and Audio, Battle Logic, Entities and Components

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Vehicles, Sound and Audio, Battle Logic, Entities and Components

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.R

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

**Additional Topics:** XML and Game Configuration, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsZero", 
    "getName", 
    "setIsZero", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Crew and Skills

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Crew and Skills

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel.getIsZero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Crew and Skills

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Crew and Skills

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel.setIsZero

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Crew and Skills

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Crew and Skills

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "getAvailableCount", 
    "getChapterID", 
    "getCount", 
    "getFullName", 
    "getGroupName", 
    "getHasVoiceover", 
    "getProgressionLevel", 
    "getSkills", 
    "getSkillsType", 
    "getState", 
    "setAvailableCount", 
    "setChapterID", 
    "setCount", 
    "setFullName", 
    "setGroupName", 
    "setHasVoiceover", 
    "setProgressionLevel", 
    "setSkills", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getAvailableCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getGroupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getHasVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Crew and Skills

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getSkillsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Crew and Skills

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setAvailableCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setGroupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setHasVoiceover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Crew and Skills

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "IN_SHOP", 
    "NOT_FULL", 
    "PROGRESSION", 
    "RECEIVED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanStates"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_TankmenVoiceoverPresenter__activateSounds", 
    "_TankmenVoiceoverPresenter__battlePass", 
    "_TankmenVoiceoverPresenter__deactivateSounds", 
    "_TankmenVoiceoverPresenter__fillModel", 
    "_TankmenVoiceoverPresenter__fillTankmanModel", 
    "_TankmenVoiceoverPresenter__fillTankmen", 
    "_TankmenVoiceoverPresenter__fillTankmenProgressionInfo", 
    "_TankmenVoiceoverPresenter__fillTankmenStateForModel", 
    "_TankmenVoiceoverPresenter__getCount", 
    "_TankmenVoiceoverPresenter__getStateForProgressionTankmanModel", 
    "_TankmenVoiceoverPresenter__getStateForShopTankmanModel", 
    "_TankmenVoiceoverPresenter__getTankmanInfo", 
    "_TankmenVoiceoverPresenter__getTankmenByPriority", 
    "_TankmenVoiceoverPresenter__getTankmenForView", 
    "_TankmenVoiceoverPresenter__onBattlePassChange", 
    "_TankmenVoiceoverPresenter__showShop", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getStopSound", 
    "_onLoading", 
    "activate", 
    "createToolTipContent", 
    "deactivate", 
    "updateInitialData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__activateSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__deactivateSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillTankmanModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmenDict, tankmenModels)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillTankmenProgressionInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankmanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillTankmenStateForModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, tankman, tankmanInfo, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getStateForProgressionTankmanModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source, chapterID, receivedCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getStateForShopTankmanModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count, availableCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getTankmanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getTankmenByPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmenDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getTankmenForView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__onBattlePassChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__showShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._getStopSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter.updateInitialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "close", 
    "getScreenID", 
    "getTankmen", 
    "getTankmenType", 
    "setScreenID", 
    "setTankmen", 
    "showShop"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel.getScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel.getTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel.getTankmenType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel.setScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel.setTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.tankmen_voiceover_view._logger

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.getDataByTankman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankman)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.getReceivedTankmenCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.getShopURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.getTankmanFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.switchHangarOverlaySoundFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (on=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_pass.tankmen_voiceover_view.urljoin

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.BattlePassSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel.getTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel.setScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel.getScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel.setTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverViewModel.getTankmenType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setSkills (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setAvailableCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getAvailableCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setGroupName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getGroupName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getSkills (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getProgressionLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setHasVoiceover (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getSkillsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getFullName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setFullName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.getHasVoiceover (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanModel.setProgressionLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.BattlePassTankmenSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.CrewMemberSkillTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.CrewMemberSkillTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.CrewMemberSkillTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.CrewMemberSkillTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.CrewMemberSkillTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanStates - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmanStates._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel.setName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel.getName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel.setIsZero (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel.getIsZero (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.SkillModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__deactivateSounds (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getTankmenForView (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getStateForShopTankmanModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getTankmenByPriority (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__onBattlePassChange (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getTankmanInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._getStopSound (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getStateForProgressionTankmanModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillTankmanModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillTankmenStateForModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillTankmenProgressionInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__showShop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__activateSounds (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setString (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addString (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.remove (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array._gorg (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tankmen_voiceover_view.Array.reserve (Runtime class dictionary)