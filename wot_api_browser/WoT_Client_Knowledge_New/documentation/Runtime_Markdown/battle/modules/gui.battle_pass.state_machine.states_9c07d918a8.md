# gui.battle_pass.state_machine.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_pass.state_machine.states
- **Objects:** 222
- **Updated:** 2026-12-02 11:04:25

## Objects

### gui.battle_pass.state_machine.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/state_machine/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "BattlePassRewardReason", 
    "BattlePassRewardStateID", 
    "CONST_CONTAINER", 
    "ChoiceItemState", 
    "ChoiceState", 
    "ConditionTransition", 
    "EVENT_BUS_SCOPE", 
    "IBattlePassController", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "LobbySimpleEvent", 
    "LobbyState", 
    "PreviewState", 
    "R", 
    "RewardAnyState", 
    "RewardState", 
    "RewardStyleState", 
    "State", 
    "StateEvent", 
    "StateFlags", 
    "StateMachineEventID", 
    "VideoState", 
    "absolute_import", 
    "asBPVideoName", 
    "dependency", 
    "g_eventBus", 
    "get3DStyleProgressToken", 
    "getStyleForChapter", 
    "getStyleInfoForChapter", 
    "isProgressionComplete", 
    "lockNotificationManager", 
    "makeChapterMediaName", 
    "makeProgressionStyleMediaName", 
    "packToken", 
    "partial", 
    "processRewardsToChoose", 
    "showBPFullscreenVideo", 
    "showBattlePass", 
    "showBattlePassAwardsWindow", 
    "showBattlePassRewardsSelectionWindow", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.BattlePassRewardReason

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.BattlePassRewardStateID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CHOICE", 
    "CHOICE_ITEM", 
    "CHOICE_PREVIEW", 
    "CHOICE_STYLE", 
    "LOBBY", 
    "LOBBY_FINAL", 
    "LOBBY_START", 
    "LOBBY_WAIT", 
    "REWARD", 
    "REWARD_ANY", 
    "REWARD_STYLE", 
    "VIDEO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.ChoiceItemState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.ChoiceItemState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.ChoiceItemState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.ChoiceState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "choiceItem", 
    "configure"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.ChoiceState.choiceItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.ChoiceState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.ChoiceState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.ChoiceState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.states.ConditionTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ConditionTransition__condition", 
    "_ConditionTransition__invert", 
    "_Node__counter", 
    "clear", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.ConditionTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.ConditionTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.ConditionTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.ConditionTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController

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

### gui.battle_pass.state_machine.states.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.state_machine.states.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.state_machine.states.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.states.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.states.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.states.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.states.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.states.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.states.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.states.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.states.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.state_machine.states.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_pass.state_machine.states.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.states.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.states.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.states.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_pass.state_machine.states.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.states.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_pass.state_machine.states.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.states.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_pass.state_machine.states.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_pass.state_machine.states.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.battle_pass.state_machine.states.INotificationWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_pass.state_machine.states.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_pass.state_machine.states.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_pass.state_machine.states.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_pass.state_machine.states.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_pass.state_machine.states.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_pass.state_machine.states.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_pass.state_machine.states.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_pass.state_machine.states.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_pass.state_machine.states.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_pass.state_machine.states.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_pass.state_machine.states.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_pass.state_machine.states.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_pass.state_machine.states.LobbySimpleEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_RESULTS_POSTED", 
    "BATTLE_RESULTS_PROCESSED", 
    "BATTLE_RESULTS_SHOW_QUEST", 
    "CHANGE_SOUND_ENVIRONMENT", 
    "CLOSE_HELPLAYOUT", 
    "EVENTS_UPDATED", 
    "HIDE_HANGAR", 
    "NOTIFY_CURSOR_DRAGGING", 
    "NOTIFY_CURSOR_OVER_3DSCENE", 
    "NOTIFY_SPACE_MOVED", 
    "PREMIUM_BOUGHT", 
    "PREMIUM_XP_BONUS_CHANGED", 
    "SHOW_HELPLAYOUT", 
    "UPDATE_TANK_PARAMS", 
    "VEHICLE_PREVIEW_HIDDEN", 
    "WAITING_HIDDEN", 
    "WAITING_SHOWN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.state_machine.states.LobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_LobbyState__battlePass", 
    "_LobbyState__notificationManager", 
    "_Node__counter", 
    "_onEntered", 
    "_onExited", 
    "configure", 
    "lobbyFinal", 
    "lobbyStart", 
    "lobbyWait"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.LobbyState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.LobbyState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.states.LobbyState.lobbyFinal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.LobbyState.lobbyStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.LobbyState.lobbyWait

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.PreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PreviewState__onHidePreview", 
    "_onEntered", 
    "_onExited"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_pass.state_machine.states.PreviewState._PreviewState__onHidePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.PreviewState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_pass.state_machine.states.PreviewState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.PreviewState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_pass.state_machine.states.PreviewState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.PreviewState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_pass.state_machine.states.R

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

### gui.battle_pass.state_machine.states.RewardAnyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_Node__counter", 
    "_RewardAnyState__battlePass", 
    "_RewardAnyState__guiLoader", 
    "_RewardAnyState__needShowBuy", 
    "_RewardAnyState__onAwardClose", 
    "_RewardAnyState__onAwardExit", 
    "_RewardAnyState__onShowBuy", 
    "_onEntered", 
    "_onExited"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.RewardAnyState._RewardAnyState__onAwardClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, newLevel, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.RewardAnyState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.RewardAnyState._RewardAnyState__onAwardExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, newLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.RewardAnyState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.RewardAnyState._RewardAnyState__onShowBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.RewardAnyState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.RewardAnyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.RewardAnyState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.RewardAnyState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.RewardAnyState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.RewardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Node__counter", 
    "configure", 
    "rewardAny", 
    "rewardStyle"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.RewardState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.RewardState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.battle_pass.state_machine.states.RewardState.rewardAny

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.RewardState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.RewardState.rewardStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.RewardState"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.RewardStyleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_RewardStyleState__battlePass", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.RewardStyleState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.RewardStyleState"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_Node__counter", 
    "_State__descendantsCache", 
    "_State__flags", 
    "_State__isEntered", 
    "_State__stateID", 
    "_onEntered", 
    "_onExited", 
    "addChild", 
    "addChildState", 
    "addTransition", 
    "clear", 
    "configure", 
    "enter", 
    "exit", 
    "getChildrenStates", 
    "getEnteredChildrenStates", 
    "getFlags", 
    "getHistoryStates", 
    "getInitial", 
    "getMachine", 
    "getRecursiveChildrenStates", 
    "getStateID", 
    "getTransitions", 
    "isAtomic", 
    "isCompound", 
    "isEntered", 
    "isFinal", 
    "isHistory", 
    "isInitial", 
    "isMachine", 
    "isParallel", 
    "isSingular", 
    "removeChild", 
    "removeChildState", 
    "removeTransition"
  ], 
  "bases": [
    "frameworks_common.state_machine.node.Node"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.addChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.addTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.state_machine.states.State.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.getChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.getEnteredChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.getHistoryStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.getInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.getRecursiveChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.getTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.isAtomic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.isEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.isParallel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.isSingular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.removeChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.State.removeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.StateEvent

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

### gui.battle_pass.state_machine.states.StateEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.StateEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_pass.state_machine.states.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.StateMachineEventID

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

### gui.battle_pass.state_machine.states.VideoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_VideoState__battlePass", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.VideoState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.state_machine.states.VideoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.asBPVideoName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filename)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.get3DStyleProgressToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonID, chapter, progressLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.getStyleForChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.getStyleInfoForChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.isProgressionComplete

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.lockNotificationManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_pass.state_machine.states.makeChapterMediaName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.makeProgressionStyleMediaName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID, styleLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_pass.state_machine.states.packToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.processRewardsToChoose

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.battle_pass.state_machine.states.showBPFullscreenVideo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_pass.state_machine.states.showBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.state_machine.states.showBattlePassAwardsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_pass.state_machine.states.showBattlePassRewardsSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID=0, level=0, onRewardsReceivedCallback=, onCloseCallback=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.battle_pass.state_machine.states.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.battle_pass.state_machine.states.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.states.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.ConditionTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.battle_pass.state_machine.states.ConditionTransition - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.ConditionTransition.clear (Runtime class dictionary)
- gui.battle_pass.state_machine.states.ConditionTransition - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.ConditionTransition.execute (Runtime class dictionary)
- gui.battle_pass.state_machine.states.RewardAnyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.RewardAnyState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.RewardAnyState._RewardAnyState__onAwardClose (Runtime class dictionary)
- gui.battle_pass.state_machine.states.RewardAnyState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.RewardAnyState._RewardAnyState__onShowBuy (Runtime class dictionary)
- gui.battle_pass.state_machine.states.RewardAnyState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.RewardAnyState._RewardAnyState__onAwardExit (Runtime class dictionary)
- gui.battle_pass.state_machine.states.RewardAnyState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.RewardAnyState._onExited (Runtime class dictionary)
- gui.battle_pass.state_machine.states.RewardAnyState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.RewardAnyState._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.StateEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.StateEvent - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.StateEvent.getArgument (Runtime class dictionary)
- gui.battle_pass.state_machine.states.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_pass.state_machine.states.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_pass.state_machine.states.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_pass.state_machine.states.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_pass.state_machine.states.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_pass.state_machine.states.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_pass.state_machine.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.LobbyState.configure (Runtime class dictionary)
- gui.battle_pass.state_machine.states.LobbyState - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.LobbyState.lobbyWait (Runtime property descriptor)
- gui.battle_pass.state_machine.states.LobbyState - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.LobbyState.lobbyStart (Runtime property descriptor)
- gui.battle_pass.state_machine.states.LobbyState - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.LobbyState.lobbyFinal (Runtime property descriptor)
- gui.battle_pass.state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.LobbyState._onExited (Runtime class dictionary)
- gui.battle_pass.state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.LobbyState._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.LobbySimpleEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_pass.state_machine.states.RewardStyleState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.RewardStyleState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.RewardStyleState._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.RewardState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.RewardState - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.RewardState.rewardStyle (Runtime property descriptor)
- gui.battle_pass.state_machine.states.RewardState - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.RewardState.rewardAny (Runtime property descriptor)
- gui.battle_pass.state_machine.states.RewardState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.RewardState.configure (Runtime class dictionary)
- gui.battle_pass.state_machine.states.BattlePassRewardStateID - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.state_machine.states.ChoiceItemState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.ChoiceItemState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.ChoiceItemState._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.BattlePassRewardReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.state_machine.states.StateMachineEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.State - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.getMachine (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.isMachine (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.addChild (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.getTransitions (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.isSingular (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State._onExited (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.isInitial (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.getHistoryStates (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.isParallel (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.removeTransition (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.isEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.isCompound (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.exit (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.addChildState (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.isHistory (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.isAtomic (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.configure (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.getInitial (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.removeChildState (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.addTransition (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.clear (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.isFinal (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.getChildrenStates (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.removeChild (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.getStateID (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.enter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State.getFlags (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.State._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.VideoState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.VideoState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.VideoState._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_pass.state_machine.states.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.IGuiLoader.scale (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IGuiLoader.fini (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IGuiLoader - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.IGuiLoader.init (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.battle_pass.state_machine.states.ChoiceState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.ChoiceState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.ChoiceState.configure (Runtime class dictionary)
- gui.battle_pass.state_machine.states.ChoiceState - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.ChoiceState.choiceItem (Runtime property descriptor)
- gui.battle_pass.state_machine.states.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.state_machine.states.INotificationWindowController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.INotificationWindowController.lock (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.INotificationWindowController.clear (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.battle_pass.state_machine.states.INotificationWindowController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.INotificationWindowController.unlock (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.INotificationWindowController.append (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController - **DECLARES_PROPERTY** -> gui.battle_pass.state_machine.states.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.battle_pass.state_machine.states.INotificationWindowController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.battle_pass.state_machine.states.PreviewState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.PreviewState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.PreviewState._onExited (Runtime class dictionary)
- gui.battle_pass.state_machine.states.PreviewState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.PreviewState._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.PreviewState - **DECLARES_METHOD** -> gui.battle_pass.state_machine.states.PreviewState._PreviewState__onHidePreview (Runtime class dictionary)