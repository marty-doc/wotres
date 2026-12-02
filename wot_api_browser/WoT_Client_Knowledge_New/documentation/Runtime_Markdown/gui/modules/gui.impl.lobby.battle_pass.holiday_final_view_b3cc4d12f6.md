# gui.impl.lobby.battle_pass.holiday_final_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_pass.holiday_final_view
- **Objects:** 210
- **Updated:** 2026-12-02 11:10:41

## Objects

### gui.impl.lobby.battle_pass.holiday_final_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_pass/holiday_final_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BattlePassAwardsManager", 
    "BattlePassConsts", 
    "BattlePassTankmenSource", 
    "ChapterState", 
    "ChapterStates", 
    "EVENT_BUS_SCOPE", 
    "FinalReward", 
    "FinalRewardTypes", 
    "HolidayFinalPresenter", 
    "HolidayFinalViewModel", 
    "IBattlePassController", 
    "IItemsCache", 
    "R", 
    "TYPE_CHECKING", 
    "ViewComponent", 
    "_CHAPTER_STATES", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "getAllFinalRewards", 
    "getReceivedTankmenCount", 
    "getTankmenShopPackages", 
    "getVehicleInfoForChapter", 
    "isSeasonEndingSoon", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "replaceNoneKwargsModel", 
    "selectVehicleInHangar", 
    "showBattlePassTankmenVoiceover", 
    "showFinalRewardPreviewBattlePassState", 
    "showHangar", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassAwardsManager__bonusesLayoutController", 
    "composeBonuses", 
    "getBigIcon", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "uniteTokenBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.composeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.hideInvisible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.sortBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.uniteTokenBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassConsts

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

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassTankmenSource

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.ChapterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOT_STARTED", 
    "PAUSED", 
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

### gui.impl.lobby.battle_pass.holiday_final_view.ChapterState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ChapterState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.ChapterStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOTSTARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.ChapterStates._member_type_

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
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ChapterStates"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.holiday_final_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.holiday_final_view.FinalReward

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ATTACHMENTS_SET", 
    "BATTLE_QUEST", 
    "PROGRESSIVE_STYLE", 
    "STYLE", 
    "TANKMAN", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.FinalReward._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.FinalReward"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.FinalRewardTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "STYLE", 
    "TANKMAN", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.FinalRewardTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.FinalRewardTypes"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_HolidayFinalPresenter__battlePass", 
    "_HolidayFinalPresenter__fillModel", 
    "_HolidayFinalPresenter__getFinalRewardType", 
    "_HolidayFinalPresenter__getRewards", 
    "_HolidayFinalPresenter__isTankmenReceived", 
    "_HolidayFinalPresenter__itemsCache", 
    "_HolidayFinalPresenter__onAwardViewClose", 
    "_HolidayFinalPresenter__onBattlePassSettingsChanged", 
    "_HolidayFinalPresenter__onPreview", 
    "_HolidayFinalPresenter__setChapter", 
    "_HolidayFinalPresenter__showHangar", 
    "_HolidayFinalPresenter__showRewards", 
    "_HolidayFinalPresenter__showTankmen", 
    "_HolidayFinalPresenter__takeAllRewards", 
    "_HolidayFinalPresenter__update", 
    "_HolidayFinalPresenter__updateDetailRewards", 
    "_HolidayFinalPresenter__updateRewardChoice", 
    "_HolidayFinalPresenter__updateState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "getTooltipData", 
    "updateInitialData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__getFinalRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__isTankmenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shopPackages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__onAwardViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__onBattlePassSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__onPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__setChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__showHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__showRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__showTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__updateDetailRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__updateRewardChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter.updateInitialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BUY_STATE", 
    "FINAL_STATE", 
    "REWARDS_STATE", 
    "SELECTABLE_REWARDS_STATE", 
    "TANKMEN_STATE", 
    "_initialize", 
    "awardsWidget", 
    "getAwardsWidgetType", 
    "getChapterID", 
    "getChapterState", 
    "getCurrentLevel", 
    "getFinalRewardType", 
    "getIsChooseRewardsEnabled", 
    "getIsSeasonEndingSoon", 
    "getNotChosenRewardCount", 
    "getRewardsType", 
    "getState", 
    "onClose", 
    "onPreviewVehicle", 
    "onTakeRewardsClick", 
    "rewards", 
    "setChapterID", 
    "setChapterState", 
    "setCurrentLevel", 
    "setFinalRewardType", 
    "setIsChooseRewardsEnabled", 
    "setIsSeasonEndingSoon", 
    "setNotChosenRewardCount", 
    "setState", 
    "showHangar", 
    "showTankmen"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.awardsWidget

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getAwardsWidgetType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getFinalRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getIsChooseRewardsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getIsSeasonEndingSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setFinalRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setIsChooseRewardsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setIsSeasonEndingSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController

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

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.R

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

### gui.impl.lobby.battle_pass.holiday_final_view.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent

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

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.battle_pass.holiday_final_view.getAllFinalRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.getReceivedTankmenCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.getTankmenShopPackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.battle_pass.holiday_final_view.getVehicleInfoForChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.isSeasonEndingSoon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.holiday_final_view.selectVehicleInHangar

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.showBattlePassTankmenVoiceover

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.holiday_final_view.showFinalRewardPreviewBattlePassState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.holiday_final_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_pass.holiday_final_view.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__isTankmenReceived (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__updateDetailRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__updateRewardChoice (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__showRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__onPreview (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__showHangar (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__getFinalRewardType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__setChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__updateState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__getRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__showTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__onAwardViewClose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ChapterState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.ChapterState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ChapterState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.FinalReward - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.FinalReward - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.FinalReward - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.FinalReward._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.uniteTokenBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.getBigIcon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.sortBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.hideInvisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.composeBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.FinalRewardTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.FinalRewardTypes - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.FinalRewardTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.holiday_final_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.holiday_final_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassTankmenSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.ChapterStates - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.ChapterStates - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.ChapterStates._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.awardsWidget (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setIsChooseRewardsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setIsSeasonEndingSoon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getAwardsWidgetType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getIsSeasonEndingSoon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getFinalRewardType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getIsChooseRewardsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.rewards (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setFinalRewardType (Runtime class dictionary)