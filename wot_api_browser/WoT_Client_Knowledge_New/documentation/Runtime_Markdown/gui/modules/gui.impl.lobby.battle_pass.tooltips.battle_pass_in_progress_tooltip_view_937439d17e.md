# gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view
- **Objects:** 316
- **Updated:** 2026-12-02 11:10:45

## Objects

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "Array", 
    "BattlePassConsts", 
    "BattlePassInProgressTooltipView", 
    "BattlePassInProgressTooltipViewModel", 
    "ChapterType", 
    "IBattlePassController", 
    "IBattleRoyaleController", 
    "ILobbyContext", 
    "OrderedDict", 
    "R", 
    "RewardPointsByPlaceModel", 
    "RewardPointsModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "extractMinValueFromRange", 
    "g_prbLoader", 
    "getChapterType", 
    "getFormattedTimeLeft", 
    "getMergedWotPlusPointsList", 
    "getPreQueueName", 
    "getSupportedCurrentArenaBonusType", 
    "getWotPlusBattlePassTier", 
    "getWotPlusPerBattlePoints", 
    "isPostProgressionChapter", 
    "isSeasonEndingSoon", 
    "isValidWotPlusTier", 
    "packBonusModelAndTooltipData"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.removeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassConsts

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BattlePassInProgressTooltipView__battlePass", 
    "_BattlePassInProgressTooltipView__battleRoyaleController", 
    "_BattlePassInProgressTooltipView__battleType", 
    "_BattlePassInProgressTooltipView__createBattleRoyalePointsBlock", 
    "_BattlePassInProgressTooltipView__getAwards", 
    "_BattlePassInProgressTooltipView__getBattleRoyalePoints", 
    "_BattlePassInProgressTooltipView__lobbyContext", 
    "_BattlePassInProgressTooltipView__updateBattleRoyalePoints", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_customBattleTypeIcon", 
    "_hasRewardPoints", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointsByMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, rewardsList, level, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameMode, externapPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, availableBPTier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._customBattleTypeIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._hasRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_initialize", 
    "battleRoyaleRewardPoints", 
    "getBattleRoyaleRewardPointsType", 
    "getBattleType", 
    "getChapter", 
    "getChapterType", 
    "getCurrentPoints", 
    "getCustomBattleTypeIcon", 
    "getExpireTime", 
    "getIsBattlePassPurchased", 
    "getIsWotPlusShown", 
    "getLevel", 
    "getMaxPoints", 
    "getNotChosenRewardCount", 
    "getRewardPointsType", 
    "getRewardsCommonType", 
    "getRewardsEliteType", 
    "getTimeTillEnd", 
    "rewardPoints", 
    "rewardsCommon", 
    "rewardsElite", 
    "setBattleType", 
    "setChapter", 
    "setChapterType", 
    "setCurrentPoints", 
    "setCustomBattleTypeIcon", 
    "setExpireTime", 
    "setIsBattlePassPurchased", 
    "setIsWotPlusShown", 
    "setLevel", 
    "setMaxPoints", 
    "setNotChosenRewardCount", 
    "setTimeTillEnd"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.battleRoyaleRewardPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getBattleRoyaleRewardPointsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getChapterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getCustomBattleTypeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getIsBattlePassPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getIsWotPlusShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getMaxPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getRewardPointsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getRewardsCommonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getRewardsEliteType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getTimeTillEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.rewardPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.rewardsCommon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.rewardsElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setChapterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setCustomBattleTypeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setIsBattlePassPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setIsWotPlusShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setMaxPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setTimeTillEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ChapterType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMMON", 
    "EXTRA", 
    "HOLIDAY", 
    "POST_PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ChapterType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ChapterType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Vehicles

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getExternalPoints", 
    "getPlace", 
    "getPoints", 
    "setExternalPoints", 
    "setPlace", 
    "setPoints"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.getExternalPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.getPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.setExternalPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.setPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.setPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getExternalPointsLose", 
    "getExternalPointsWin", 
    "getIsSpecial", 
    "getPointsLose", 
    "getPointsWin", 
    "getTopCount", 
    "setExternalPointsLose", 
    "setExternalPointsWin", 
    "setIsSpecial", 
    "setPointsLose", 
    "setPointsWin", 
    "setTopCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getExternalPointsLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getExternalPointsWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getIsSpecial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getPointsLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getPointsWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getTopCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setExternalPointsLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setExternalPointsWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setIsSpecial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setPointsLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setPointsWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setTopCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.extractMinValueFromRange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fromIndex, toIndex, targetList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getChapterType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getFormattedTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getMergedWotPlusPointsList

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getPreQueueName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getSupportedCurrentArenaBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getWotPlusBattlePassTier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getWotPlusPerBattlePoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.isPostProgressionChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.isSeasonEndingSoon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.isValidWotPlusTier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tierID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._hasRewardPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._customBattleTypeIcon (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getBattleRoyaleRewardPointsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getTimeTillEnd (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getIsWotPlusShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getChapterType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.rewardsElite (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setIsWotPlusShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.rewardsCommon (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getMaxPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getCurrentPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setChapterType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getExpireTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.battleRoyaleRewardPoints (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getRewardsCommonType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.rewardPoints (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setCustomBattleTypeIcon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setIsBattlePassPurchased (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getCustomBattleTypeIcon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getRewardsEliteType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getIsBattlePassPurchased (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setTimeTillEnd (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setExpireTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getRewardPointsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setCurrentPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setMaxPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.getPlace (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.getPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.setExternalPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.getExternalPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.setPlace (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.setPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ChapterType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ChapterType - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ChapterType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setString (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addString (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.remove (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array._gorg (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.reserve (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getTopCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setExternalPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setExternalPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getExternalPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getExternalPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getIsSpecial (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setTopCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setIsSpecial (Runtime class dictionary)