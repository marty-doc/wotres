# gui.impl.lobby.battle_pass.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_pass.states
- **Objects:** 230
- **Updated:** 2026-12-02 11:10:42

## Objects

### gui.impl.lobby.battle_pass.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_pass/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "BattlePassState", 
    "BuyLevelsBattlePassState", 
    "BuyPassBattlePassState", 
    "BuyPassRewardsBattlePassState", 
    "ChapterChoiceBattlePassState", 
    "HijackTransition", 
    "HolidayFinalBattlePassState", 
    "IBattlePassController", 
    "IGuiLoader", 
    "LobbyState", 
    "LobbyStateDescription", 
    "PostProgressionBattlePassState", 
    "ProgressionBattlePassState", 
    "R", 
    "STATES", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "TYPE_CHECKING", 
    "TankmenBattlePassState", 
    "TransitionType", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewLobbyState", 
    "_BP", 
    "_BattlePassPresenterState", 
    "_INITIAL_STATE_ID", 
    "_isHoliday", 
    "_isHolidayComplete", 
    "_shouldNavigateToProgression", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getExtraVideoURL", 
    "getInfoPageURL", 
    "getIntroVideoURL", 
    "getLobbyStateMachine", 
    "int2roman", 
    "isExtraChapterSeen", 
    "isExtraIntroVideoEnabled", 
    "isExtraVideoShown", 
    "isIntroEnabled", 
    "isIntroShown", 
    "isIntroVideoEnabled", 
    "isIntroVideoShown", 
    "isRomanNumberForbidden", 
    "nextTick", 
    "registerStates", 
    "registerTransitions", 
    "setExtraChapterSeen", 
    "setExtraVideoShown", 
    "setIntroVideoShown", 
    "showBrowserOverlayView", 
    "showIntroView", 
    "showOverlayVideo", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.BattlePassState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.BattlePassState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.BattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.BattlePassState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.BattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.BattlePassState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.BattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.BattlePassState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.BattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.BuyLevelsBattlePassState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.BuyLevelsBattlePassState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.BuyLevelsBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.BuyPassBattlePassState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.BuyPassBattlePassState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.BuyPassBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.BuyPassBattlePassState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.BuyPassBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.BuyPassRewardsBattlePassState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.BuyPassRewardsBattlePassState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.BuyPassRewardsBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_ChapterChoiceBattlePassState__battlePass", 
    "_ChapterChoiceBattlePassState__gui", 
    "_ChapterChoiceBattlePassState__onExtraVideoShown", 
    "_ChapterChoiceBattlePassState__onIntroShown", 
    "_ChapterChoiceBattlePassState__onVideoShown", 
    "_ChapterChoiceBattlePassState__showIntros", 
    "_ChapterChoiceBattlePassState__updateSelectedChapter", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getNavigationDescriptionArgs", 
    "_getNavigationInfos", 
    "_onEntered", 
    "_onExited", 
    "compareParams", 
    "goTo", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__onExtraVideoShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__onIntroShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__onVideoShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__showIntros

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__updateSelectedChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._getNavigationDescriptionArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._getNavigationInfos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.HijackTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.HijackTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.HijackTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "goTo", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController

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

### gui.impl.lobby.battle_pass.states.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.states.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_pass.states.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_pass.states.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_pass.states.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_pass.states.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.states.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.states.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.states.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.states.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.states.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_pass.states.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.states.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_pass.states.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.states.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IBattlePassController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.states.IGuiLoader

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

### gui.impl.lobby.battle_pass.states.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_pass.states.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_pass.states.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.impl.lobby.battle_pass.states.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.states.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.states.LobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.battle_pass.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_pass.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.LobbyStateDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.ProgressionBattlePassState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.ProgressionBattlePassState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ProgressionBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.ProgressionBattlePassState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ProgressionBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.R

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

### gui.impl.lobby.battle_pass.states.StateFlags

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

### gui.impl.lobby.battle_pass.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.TankmenBattlePassState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.states.TankmenBattlePassState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.TankmenBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.states.TankmenBattlePassState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.TankmenBattlePassState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_pass.states.TransitionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.TransitionType._member_type_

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
  "owner_class": "gui.impl.lobby.battle_pass.states.TransitionType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_pass.states.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_pass.states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_pass.states.ViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_pass.states.ViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ViewLobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_pass.states.ViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states.ViewLobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_pass.states._BP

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

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getNavigationDescriptionArgs", 
    "_getNavigationInfos", 
    "_onEntered", 
    "_onExited", 
    "addNavigationTransition", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState._getNavigationDescriptionArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState._getNavigationInfos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states._BattlePassPresenterState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.states._BattlePassPresenterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states._INITIAL_STATE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

140997

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states._isHoliday

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states._isHolidayComplete

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states._shouldNavigateToProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_pass.states.getExtraVideoURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_pass.states.getInfoPageURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.getIntroVideoURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.isExtraChapterSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.isExtraIntroVideoEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.isExtraVideoShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.isIntroEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.isIntroShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.isIntroVideoEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.isIntroVideoShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.isRomanNumberForbidden

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.impl.lobby.battle_pass.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.setExtraChapterSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_pass.states.setExtraVideoShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_pass.states.setIntroVideoShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_pass.states.showIntroView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.battle_pass.states.showOverlayVideo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_pass.states.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.impl.lobby.battle_pass.states.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState - **INHERITS** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.PostProgressionBattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.BuyPassBattlePassState - **INHERITS** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.BuyPassBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.BuyPassBattlePassState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.BuyPassBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.BuyPassBattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.BuyLevelsBattlePassState - **INHERITS** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.BuyLevelsBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.BuyLevelsBattlePassState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.states.ViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.ViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.TransitionType - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.TransitionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **INHERITS** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__onIntroShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._getNavigationDescriptionArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__showIntros (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._onExited (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.compareParams (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState.goTo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._getNavigationInfos (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__onExtraVideoShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__updateSelectedChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ChapterChoiceBattlePassState._ChapterChoiceBattlePassState__onVideoShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ProgressionBattlePassState - **INHERITS** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.ProgressionBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ProgressionBattlePassState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.ProgressionBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.ProgressionBattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState._getNavigationInfos (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState._getNavigationDescriptionArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState._onExited (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states._BattlePassPresenterState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.TankmenBattlePassState - **INHERITS** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.TankmenBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.TankmenBattlePassState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.TankmenBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.TankmenBattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.HijackTransition - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.HijackTransition.execute (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.HijackTransition - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.HijackTransition.getPriority (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.BattlePassState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.BattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.BattlePassState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.BattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.BattlePassState.registerStates (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.BattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.BattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.BattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.BattlePassState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.BuyPassRewardsBattlePassState - **INHERITS** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.BuyPassRewardsBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.BuyPassRewardsBattlePassState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState - **INHERITS** -> gui.impl.lobby.battle_pass.states._BattlePassPresenterState (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState.goTo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.HolidayFinalBattlePassState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.states.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.battle_pass.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.battle_pass.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.states.LobbyState._onEntered (Runtime class dictionary)