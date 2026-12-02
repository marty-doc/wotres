# gui.battle_pass.state_machine.delegator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_pass.state_machine.delegator
- **Objects:** 134
- **Updated:** 2026-12-02 11:04:24

## Objects

### gui.battle_pass.state_machine.delegator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/state_machine/delegator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BPReason", 
    "BattlePassRewardLogic", 
    "IBattlePassController", 
    "IItemsCache", 
    "StateEvent", 
    "StateMachineEventID", 
    "StringEvent", 
    "absolute_import", 
    "dependency", 
    "separateRewards", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.BPReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE", 
    "DEFAULT", 
    "INVOICE", 
    "PURCHASE_BATTLE_PASS", 
    "PURCHASE_BATTLE_PASS_LEVELS", 
    "PURCHASE_BATTLE_PASS_MULTIPLE", 
    "PURCHASE_BATTLE_PASS_WITH_LEVELS", 
    "PURCHASE_REASONS", 
    "REASONS_WITH_STARTER_PACK", 
    "SELECT_CHAPTER", 
    "SELECT_REWARD", 
    "STYLE_UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_BattlePassRewardLogic__battlePassController", 
    "_BattlePassRewardLogic__getChapterFromRewardsToChoose", 
    "_BattlePassRewardLogic__getValidRewardsToChoose", 
    "_BattlePassRewardLogic__itemsCache", 
    "_BattlePassRewardLogic__machine", 
    "_BattlePassRewardLogic__startAfterTurningOnMachine", 
    "extendRewards", 
    "getChosenStyleChapter", 
    "getLeftRewardsCount", 
    "getRewardsToChoose", 
    "hasActiveFlow", 
    "hasRewardToChoose", 
    "postClosePreview", 
    "postPreviewOpen", 
    "postStateEvent", 
    "postStringEvent", 
    "setChapterForStyle", 
    "start", 
    "startManualFlow", 
    "startRewardFlow", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic._BattlePassRewardLogic__getChapterFromRewardsToChoose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rewardsToChoose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic._BattlePassRewardLogic__getValidRewardsToChoose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsToChoose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.extendRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getChosenStyleChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getLeftRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getRewardsToChoose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.hasActiveFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.hasRewardToChoose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postClosePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postPreviewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postStringEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.setChapterForStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.startManualFlow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.startRewardFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards, data, packageRewards, starterPack)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController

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

### gui.battle_pass.state_machine.delegator.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.delegator.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.delegator.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.state_machine.delegator.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.delegator.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.delegator.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.delegator.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.delegator.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.delegator.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.delegator.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.delegator.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.delegator.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.delegator.StateEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.state_machine.delegator.StateEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.delegator.StateEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.state_machine.delegator.StateMachineEventID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE_PREVIEW", 
    "OPEN_PREVIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.state_machine.delegator.StringEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.state_machine.delegator.StringEvent.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.delegator.StringEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.state_machine.delegator.separateRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- gui.battle_pass.state_machine.delegator.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getLeftRewardsCount (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postStateEvent (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getChosenStyleChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.stop (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postPreviewOpen (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.startRewardFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postStringEvent (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postClosePreview (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.startManualFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic._BattlePassRewardLogic__getValidRewardsToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.setChapterForStyle (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.hasActiveFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.hasRewardToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.extendRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic._BattlePassRewardLogic__getChapterFromRewardsToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getRewardsToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.start (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.StateEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.StateEvent - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.StateEvent.getArgument (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.state_machine.delegator.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.delegator.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_pass.state_machine.delegator.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.delegator.IItemsCache.items (Runtime property descriptor)
- gui.battle_pass.state_machine.delegator.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.delegator.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_pass.state_machine.delegator.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IItemsCache.update (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IItemsCache.fini (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IItemsCache.init (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IItemsCache - **DECLARES_METHOD** -> gui.battle_pass.state_machine.delegator.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_pass.state_machine.delegator.StringEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.StringEvent - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.delegator.StringEvent.token (Runtime property descriptor)
- gui.battle_pass.state_machine.delegator.BPReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.StateMachineEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)